# arra-thesis

Azzahra Putriya Ahmad (10223085)

## Setup

This repo uses `AGENTS.md` for agent instructions (`CLAUDE.md` points to it for Claude Code) and [Academic Research Skills](https://github.com/Imbad0202/academic-research-skills) (ARS) for research workflows.

- **Claude Code:** Open this folder and trust it, then accept the prompt to install the `academic-research-skills` plugin (configured in `.claude/settings.json`). Turn on auto-update in `/plugin`.
- **Other agents (Codex, Cursor, Antigravity, etc.):** They read `AGENTS.md` automatically. Install ARS using your agent's skill loader or the companion [academic-research-skills-codex](https://github.com/Imbad0202/academic-research-skills-codex) suite if needed.

Check it works: run `/ars-plan` and describe the thesis.

### Paper search

Agents search paper databases through [paper-search-mcp](https://github.com/openags/paper-search-mcp). Set it up once per machine:

1. Install [uv](https://docs.astral.sh/uv/), then run `uv tool install paper-search-mcp --with "mcp<2"`. The pin is needed: version 0.1.4 doesn't declare it and fails to start with `mcp` 2.x.
2. Register `paper-search-mcp` as an MCP server named `paper-search` for your agent. In T3 Code it is set for this project; in Claude Code, run `claude mcp add paper-search -- paper-search-mcp`.
3. Optional: put a free Semantic Scholar key in `~/.config/paper-search-mcp/.env` as `PAPER_SEARCH_MCP_SEMANTIC_SCHOLAR_API_KEY=...` to avoid rate limits. For better full-text coverage, add `PAPER_SEARCH_MCP_UNPAYWALL_EMAIL=` (any contact email) and a free [CORE](https://core.ac.uk/services/api) key as `PAPER_SEARCH_MCP_CORE_API_KEY=`. Keys never go in this repo.

Sci-Hub stays off; see `AGENTS.md`.

## Building the PDF

1. Install Python 3 and [tectonic](https://tectonic-typesetting.github.io/en-US/install.html).
2. Run `make`. The PDF is written to `build/main.pdf`.
   `make` checks the writing rules first and stops if one is broken. CI runs the same check on every PR.
3. Run `make style` to check spelling against KBBI, decimal commas and italics. If it lists words not checked yet, run `make kbbi` (needs internet) and commit `style/kbbi.tsv`.

| Path | What goes there |
|---|---|
| `template/` | ITB Sarjana Fisika thesis class and logo |
| `thesis/main.tex` | Title, name, supervisors, and the order of pages |
| `thesis/front/` | Abstrak, abstract, kata pengantar |
| `thesis/chapters/` | One `.tex` file per chapter |
| `thesis/references.bib` | All references |
| `thesis/figures/` | Images |
| `research/` | Why we chose what we chose, by topic. Start at `research/README.md` |

## Writing without LaTeX

You don't need to know LaTeX. In T3 Code, press **Lihat PDF** at the top of the
project. The thesis PDF opens in the side panel and updates itself whenever an
agent changes the text. Read it there, then tell the agent what to change in
plain words: quote a sentence, or name a section or a topic.

- "Kalimat 'Pasir lepas jenuh ...' kurang jelas, perbaiki."
- "Tambahkan paragraf di Bab II tentang pengaruh frekuensi getaran."
- "Buat subbab baru di Bab III tentang persiapan sampel."

The agent handles the LaTeX, the checks and the PR. When you're happy with the
changes, say so, and the agent opens a PR. It merges only when you tell it to.
Without T3 Code, run `make preview` and open http://127.0.0.1:8765/.

This shortcut is only for small edits. Research, questions about the thesis's
direction, your supervisor's comments on a draft, and new sections still go
through the full ARS flow below, which checks with you at every stage. To use
it for anything, ask to be guided or use an `/ars-*` command.

## Where to start

| I want to... | Say or run |
|---|---|
| Shape a vague idea into a research question | Describe the idea, ask to be guided |
| Plan chapters | `/ars-plan` |
| Get a literature review | `/ars-lit-review "topic"` |
| Get a draft reviewed | "Review this paper", then attach it |
| Go from question to finished paper | "I want a complete research paper about ..." |

ARS stops at every stage for your confirmation. You stay the author.

## How changes land

Every change goes through a PR, one per piece of progress (a finding, a chapter plan, a draft section). PRs are squash-merged, so each one becomes a single commit on `main`. Details are in `AGENTS.md`.
