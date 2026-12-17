<!-- Generated from skills.yml. Edit that file, or templates/README.md.j2, not this one. -->
# Agent Armory

A curated, self-updating catalog of skills and tools for AI coding agents. 19 entries in 9 categories.

**Jump to:** [Coding workflow](#coding) (4) · [Review and security](#security) (2) · [Token efficiency](#efficiency) (1) · [Design](#design) (4) · [Video and media](#media) (1) · [Writing](#writing) (1) · [Learning](#learning) (2) · [Agent tools and models](#tools) (3) · [Standards](#standards) (1)

<a id="coding"></a>
## Coding workflow

| Name | What it does | Type | Stars | License | Updated |
|---|---|---|---|---|---|
| **[ponytail](https://github.com/DietrichGebert/ponytail)**<br>DietrichGebert/ponytail | Pushes your agent toward the simplest solution, and toward not writing code it doesn't need. | skill | 214.8k | MIT | Dec 2026 |
| **[pstack](https://github.com/cursor/plugins/tree/main/pstack)**<br>cursor/plugins | A set of engineering skills for writing less but better code, from a Cursor engineer. Works in Cursor and Claude Code. | skill | 25.7k | Not listed | Dec 2026 |
| **[elephant-goldfish-model](https://github.com/google/elephant-goldfish-model)**<br>google/elephant-goldfish-model | One agent drafts a software spec with full context, then fresh reviewers with no context look for gaps. | skill | 27.4k | Apache-2.0 | Dec 2026 |
| **[Matt Pocock's skills](https://github.com/mattpocock/skills)**<br>mattpocock/skills | Small, adaptable engineering skills, including ones that make the agent question you about a change before it starts. | skill | 349.8k | MIT | Dec 2026 |

<a id="security"></a>
## Review and security

| Name | What it does | Type | Stars | License | Updated |
|---|---|---|---|---|---|
| **[security-audit-skill](https://github.com/cloudflare/security-audit-skill)**<br>cloudflare/security-audit-skill | Runs multi-phase security audits with independently verified, machine-readable findings. | skill | 88.3k | MIT | Dec 2026 |
| **[Adversarial Review](https://heym.run/blog/ai-code-review)**<br>heym.run | Explains having a second agent argue with the first, with a prompt to try it yourself. | article |  |  |  |

<a id="efficiency"></a>
## Token efficiency

| Name | What it does | Type | Stars | License | Updated |
|---|---|---|---|---|---|
| **[caveman](https://github.com/JuliusBrussee/caveman)**<br>JuliusBrussee/caveman | Cuts token use with shorter answers and smaller tool output, while keeping the originals recoverable. | skill | 127.1k | Apache-2.0 | Dec 2026 |

<a id="design"></a>
## Design

| Name | What it does | Type | Stars | License | Updated |
|---|---|---|---|---|---|
| **[hallmark](https://github.com/Nutlope/hallmark)**<br>Nutlope/hallmark | A design skill that steers agents away from generic, AI-looking pages. Comes with fifty themes. | skill | 70.9k | MIT | Nov 2026 |
| **[frontend-slides](https://github.com/zarazhangrui/frontend-slides)**<br>zarazhangrui/frontend-slides | Creates web-based slide decks using a coding agent's frontend skills. | skill | 34.6k | MIT | Jun 2026 |
| **[beautiful-html-templates](https://github.com/zarazhangrui/beautiful-html-templates)**<br>zarazhangrui/beautiful-html-templates | A library of HTML slide templates that coding agents can choose from and fill in. | templates | 5.2k | MIT | Jun 2026 |
| **[No AI Slop Manifesto](https://www.slopmanifesto.com/)**<br>slopmanifesto.com | A manifesto against AI slop, from the speakers and attendees of AIE Code Summit 2026. | article |  |  |  |

<a id="media"></a>
## Video and media

| Name | What it does | Type | Stars | License | Updated |
|---|---|---|---|---|---|
| **[hyperframes](https://github.com/heygen-com/hyperframes)**<br>heygen-com/hyperframes | Lets coding agents create, edit and remake videos by writing HTML and rendering it to MP4. | skill | 108.8k | Apache-2.0 | Dec 2026 |

<a id="writing"></a>
## Writing

| Name | What it does | Type | Stars | License | Updated |
|---|---|---|---|---|---|
| **[linkedin-skills](https://github.com/sergebulaev/linkedin-skills)**<br>sergebulaev/linkedin-skills | Twelve skills for writing LinkedIn posts and comments, analyzing your feed and planning a publishing schedule. | skill | 6.6k | MIT | Dec 2026 |

<a id="learning"></a>
## Learning

| Name | What it does | Type | Stars | License | Updated |
|---|---|---|---|---|---|
| **[socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor)**<br>janestreet/agent\_skills | Turns an LLM into a strict tutor that teaches by asking one question at a time. | skill | 19.6k | MIT | Nov 2026 |
| **[codebase-to-course](https://github.com/zarazhangrui/codebase-to-course)**<br>zarazhangrui/codebase-to-course | Turns any codebase into an interactive, single-page course for non-technical people. | skill | 5.9k | Not listed | Mar 2026 |

<a id="tools"></a>
## Agent tools and models

| Name | What it does | Type | Stars | License | Updated |
|---|---|---|---|---|---|
| **[agent-browser](https://github.com/vercel-labs/agent-browser)**<br>vercel-labs/agent-browser | A command-line tool that lets AI agents control a browser. | tool | 56.4k | Apache-2.0 | Dec 2026 |
| **[cactus](https://github.com/cactus-compute/cactus)**<br>cactus-compute/cactus | Agentic, voice and vision AI in under 50 MB, for phones and other consumer devices. | tool | 15.5k | Apache-2.0 | Nov 2026 |
| **[Manina-4B-HD](https://manina.ai/docs/model-hd)**<br>manina.ai | An open-weights model that locates interface elements in high-resolution mobile, desktop and web screenshots. | model |  |  |  |

<a id="standards"></a>
## Standards

| Name | What it does | Type | Stars | License | Updated |
|---|---|---|---|---|---|
| **[Open Knowledge Format v0.3](https://cloud.google.com/blog/products/data-analytics/introducing-okf-v0-3)**<br>cloud.google.com | Google Cloud introduces a version of OKF built for interoperability, with new support for agent skills. | article |  |  |  |

## Adding to the list

Open [`skills.yml`](skills.yml), paste a link on its own line, and commit:

```yaml
- https://github.com/owner/repo
```

This page rebuilds itself. Add a `category`, `summary` or `why` for more detail; the top of the file shows how. The title and categories are in [`settings.yml`](settings.yml), and the layout is in [`templates/README.md.j2`](templates/README.md.j2).

To build on your own computer:

```
pip install -r requirements.txt
python scripts/build.py
```

Each project belongs to its authors. Check its license, and read a skill before you install it.
