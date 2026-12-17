"""Build README.md from skills.yml and settings.yml."""
import datetime
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "metadata.json"
FIELDS = {"url", "category", "name", "summary", "why", "type"}


def warn(message):
    print(("::warning::" if os.getenv("GITHUB_ACTIONS") else "warning: ") + message)


def load_entries(categories):
    """Read skills.yml, accepting bare URLs, and stop on mistakes."""
    raw = yaml.safe_load((ROOT / "skills.yml").read_text(encoding="utf-8")) or []
    entries, errors, seen = [], [], set()
    for number, item in enumerate(raw, 1):
        entry = {"url": item} if isinstance(item, str) else item
        if not isinstance(entry, dict) or not isinstance(entry.get("url"), str):
            errors.append(f"entry {number}: needs a url")
            continue
        url = entry["url"].strip()
        if not re.match(r"https?://[^\s<>()]+$", url):
            errors.append(f"entry {number}: not a valid web address: {url}")
        key = url.lower().rstrip("/")
        if key in seen:
            errors.append(f"{url}: listed twice")
        seen.add(key)
        unknown = set(entry) - FIELDS
        if unknown:
            errors.append(f"{url}: unknown field(s): {', '.join(map(str, unknown))}")
        category = entry.get("category")
        if category and category not in categories:
            errors.append(f"{url}: unknown category '{category}'. Use one of: {', '.join(categories)}")
        entries.append({**entry, "url": url})
    if errors:
        sys.exit("Please fix these in skills.yml:\n  " + "\n  ".join(errors))
    return entries


def github_repo(url):
    parts = urlparse(url)
    path = [p for p in parts.path.split("/") if p]
    if parts.netloc.lower() in ("github.com", "www.github.com") and len(path) >= 2:
        return path[0] + "/" + re.sub(r"\.git$", "", path[1])
    return None


def get(url, headers=None):
    request = urllib.request.Request(url, headers={"User-Agent": "skills-catalog", **(headers or {})})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read(2000000).decode("utf-8", "replace")


def fetch_repo(repo):
    headers = {"Accept": "application/vnd.github+json"}
    if os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    data = json.loads(get("https://api.github.com/repos/" + repo, headers))
    license_id = (data.get("license") or {}).get("spdx_id")
    return {
        "description": data.get("description") or "",
        "stars": data["stargazers_count"],
        "license": license_id if license_id != "NOASSERTION" else None,
        "updated": data["pushed_at"][:10],
        "archived": data["archived"],
    }


def fetch_page(url):
    page = get(url)
    title = re.search(r"<title[^>]*>(.*?)</title>", page, re.S | re.I)
    description = ""
    for tag in re.findall(r"<meta\b[^>]*>", page, re.I):
        if re.search(r'(?:name|property)=["\'](?:og:)?description["\']', tag, re.I):
            content = re.search(r'content="([^"]*)"|content=\'([^\']*)\'', tag, re.I)
            if content:
                description = content.group(1) or content.group(2) or ""
                break
    return {
        "title": html.unescape(title.group(1)).strip() if title else "",
        "description": html.unescape(description).strip(),
    }


def add_metadata(entries):
    """Fill gaps from the web, falling back to the last saved copy."""
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    fresh = {}
    for entry in entries:
        repo = github_repo(entry["url"])
        key = repo or entry["url"]
        if key not in fresh and (repo or not (entry.get("name") and entry.get("summary"))):
            try:
                fresh[key] = fetch_repo(repo) if repo else fetch_page(entry["url"])
            except (urllib.error.URLError, OSError, ValueError, KeyError) as error:
                warn(f"could not read {entry['url']} ({error}); using saved details if there are any")
                fresh[key] = cache.get(key, {})
        meta = fresh.get(key, {})
        fallback = repo.split("/")[1] if repo else meta.get("title") or urlparse(entry["url"]).netloc
        entry.update(
            name=entry.get("name") or fallback,
            summary=entry.get("summary") or meta.get("description") or "",
            why=entry.get("why") or "",
            type=entry.get("type") or "skill",
            source=repo or urlparse(entry["url"]).netloc.replace("www.", ""),
            is_repo=bool(repo),
            stars=meta.get("stars"),
            license=meta.get("license"),
            updated=meta.get("updated"),
            archived=meta.get("archived", False),
        )
    CACHE.parent.mkdir(exist_ok=True)
    saved = {key: value for key, value in sorted(fresh.items()) if value}
    CACHE.write_text(json.dumps(saved, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def short_number(value):
    if value is None:
        return ""
    return f"{value / 1000:.1f}k" if value >= 1000 else str(value)


def month(value):
    return datetime.datetime.strptime(value, "%Y-%m-%d").strftime("%b %Y") if value else ""


def clean(value):
    """Make fetched text safe to place inside HTML."""
    return html.escape(" ".join(str(value).split()))


def details(entry):
    """The small text beside each name: source, stars, license, last update."""
    parts = [entry["source"].split("/")[0]]
    if entry["type"] != "skill":
        parts.insert(0, entry["type"].capitalize())
    if entry["stars"] is not None:
        parts.append("\u2605 " + short_number(entry["stars"]))
    if entry["is_repo"]:
        parts.append(entry["license"] or "License not listed")
    if entry["updated"]:
        parts.append("Updated " + month(entry["updated"]))
    if entry["archived"]:
        parts.append("No longer maintained")
    return [clean(part) for part in parts]


def main():
    site = yaml.safe_load((ROOT / "settings.yml").read_text(encoding="utf-8"))
    entries = load_entries(site["categories"])
    add_metadata(entries)
    for entry in entries:
        entry["details"] = details(entry)
    categories = {**site["categories"], "unsorted": "Unsorted"}
    groups = []
    for key, value in categories.items():
        category = value if isinstance(value, dict) else {"name": value}
        items = [e for e in entries if (e.get("category") or "unsorted") == key]
        if items:
            groups.append({"id": key, "name": category["name"], "emoji": category.get("emoji", ""), "entries": items})

    env = Environment(
        loader=FileSystemLoader(str(ROOT / "templates")),
        undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True, keep_trailing_newline=True,
    )
    env.filters["text"] = clean
    context = {"site": site, "groups": groups, "total": len(entries)}
    (ROOT / "README.md").write_text(env.get_template("README.md.j2").render(context), encoding="utf-8")
    print(f"Built {len(entries)} entries in {len(groups)} categories.")


if __name__ == "__main__":
    main()
