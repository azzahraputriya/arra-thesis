# arra-thesis

Azzahra Putriya Ahmad's (Arra's) thesis. This repo's instructions override any parent folder's coursework instructions. They also decide how work is done and saved here, so they win over personal workflow rules that conflict with them, such as opening a PR or using another research or writing workflow.

Research and writing run through `academic-research-skills` (ARS), configured in `.claude/settings.json` for Claude Code and usable as standard `SKILL.md` skills in other agents.

**Check the tools first.** Before the first piece of thesis work in a session,
check that the ARS skills and the
`paper-search` tools are available to you. In Claude Code, a hook runs
`scripts/check_setup.py` at session start and installs ARS when it is missing.
If either is still missing, run that script yourself, follow what it says, and
tell Arra in one line. Never do work that needs ARS without it, and never
leave a missing tool unmentioned.

Codex discovers the five ARS skills in `.agents/skills/` under their short
names, e.g. `deep-research` is Claude's `academic-research-skills:deep-research`.
At the first thesis task, verify the installed plugin with
`python3 scripts/check_setup.py`. For each applicable skill, follow its
local instructions to read the full installed version before doing the work.

## Working with Arra

Arra doesn't write LaTeX and shouldn't have to learn it, or learn the tools
below. Arra reads the PDF and tells you, in plain words, what to change.
Everything technical is your job.

- **Reading:** Arra presses **Lihat PDF** in T3 Code (it runs `make preview`).
  The side panel shows `build/main.pdf` and reloads it after every edit you
  make. If the build breaks, a red bar shows the error: fix it before you
  answer.
- **Asking:** Arra quotes a sentence, or names a page, section or topic, and
  says what to do ("tambahkan paragraf tentang ...", "kalimat ini kurang
  jelas", "buat subbab baru tentang ..."). Find the place yourself (search
  `thesis/` for the quoted words) and make the change. Don't ask Arra for a
  file name or line number.
- **Answering:** say what changed in plain Bahasa Indonesia, quoting the new
  sentences as they read in the PDF, not as LaTeX. Never ask Arra to run a
  command, read a log, or edit a `.tex` file.
- **ARS:** the shortcut is only for small edits. A sentence, a paragraph,
  a number or a reordering that Arra asks for in the PDF gets edited
  directly, without an ARS mode. Everything else runs the normal ARS flow,
  with all of its stages and checkpoints, exactly as ARS defines them:
  - research, literature searches, and questions about the thesis's
    direction or research question (`deep-research`, including its guided
    Socratic mode when Arra wants to think it through);
  - a supervisor's or examiner's review of the draft, to discuss or act on
    (`academic-paper` revision coaching, which triages the comments into a
    plan with Arra before anything is changed);
  - new sections or chapters drafted from sources, citation checks, and
    simulated reviews of a draft;
  - any request where Arra names ARS, a mode or an `/ars-*` command, or asks
    to be guided, even for a small edit.

  When unsure which kind a request is, ask Arra in one line. Never shorten
  an ARS flow Arra started, and never skip one of its checkpoints. The
  shortcut only takes LaTeX and tooling off Arra's hands: in every flow,
  speak plainly and do the LaTeX and checks yourself.
- **Saving:** every rule below (lint, style, KBBI, research trail) still
  applies, and you do all of it. Save progress yourself, without waiting for
  Arra: commit and push straight to `main` after every piece of progress (see
  "How changes land"), then tell Arra in one line what it records.

## Writing in LaTeX

The thesis output is LaTeX, built with `make` (tectonic) into `build/main.pdf`.
The body is in Bahasa Indonesia, with an English abstract next to the Indonesian one.
When an ARS skill produces thesis text, follow these rules over its defaults:

- `template/itbfisika.cls` is the ITB Sarjana Fisika format. Never edit it
  while writing, and never generate your own preamble or document class.
  Change it only when asked to change the format itself, in its own commit.
- `thesis/main.tex` holds the identity (`\judul`, `\penulis`, `\pembimbing`,
  ...) and the page order. Fixed pages are commands (`\sampul`,
  `\pengesahan`, `\daftarisi`, ...). Don't rewrite them by hand.
- Front matter lives in `thesis/front/`, inside the class's environments:
  `abstrak`, `abstract` (English), `katapengantar`, `daftarnotasi`,
  `daftarsingkatan`.
- Each chapter is one file, `thesis/chapters/NN-name.tex`, starting at
  `\chapter{UPPERCASE TITLE}`, e.g. `\chapter{TINJAUAN PUSTAKA}`. Chapter
  files hold body text only, with no preamble. Add each new chapter to
  `thesis/main.tex` with `\input`, not `\include` (tectonic's BibTeX run
  fails on the extra files `\include` makes).
- References go in `thesis/references.bib` with `AuthorYear` keys. Cite with
  `\cite{key}` or `\cite{a,b}`, which prints [Author, Year]. `\citet` /
  `\citep` don't exist in this class. The list is APA-like and only shows
  works that are cited. If a template rule conflicts with an ARS default,
  the template wins.
- Figures go in `thesis/figures/` as PDF, PNG or JPG (not EPS: tectonic
  can't read it). Use `\includegraphics{name}`, no folder prefix.
- Run `make` after writing and fix every problem before committing.
  `make` runs `scripts/lint.py` first, which checks the rules above, and
  stops before compiling if any rule is broken. CI runs `make lint` (the
  check plus its tests) on every push. When a new writing rule is agreed, add
  it to the linter with a test in `scripts/test_lint.py`.
- Write in the agreed style (`research/writing.md`): decimal comma (`0,5`),
  KBBI standard spelling, and foreign terms in `\textit{}`. Run `make style`
  to check. It warns about words not checked yet: run `make kbbi`, which
  looks them up on KBBI daring (about 100 a day without an account; run it
  again the next day for the rest), and commit the updated `style/kbbi.tsv`.
  The final defense PDF must pass `make style STRICT=1`, with every word
  checked. Add
  a word KBBI lacks to `style/allow.txt` only when it is correct as written
  (a unit, a name); never to silence a real spelling error. CI runs
  `make style` as its own check on every push.

## Finding papers

The `paper-search` MCP server
([openags/paper-search-mcp](https://github.com/openags/paper-search-mcp))
searches paper databases directly. Use it first in every literature search,
including ARS's search stages, and fall back to web search for what it
misses. It is registered per machine, not in this repo (setup in
`README.md`).

- Prefer Crossref, OpenAlex, Semantic Scholar, arXiv and CORE for this
  thesis. Skip the biomedical sources (PubMed, PMC, bioRxiv, medRxiv) unless
  the topic needs them, and treat Google Scholar results as unreliable.
- Its metadata can be wrong (e.g. a `1970-01-01` date when the year is
  missing). Check every reference before it goes into
  `thesis/references.bib`, with ARS's citation check.
- Download only open-access copies, into `downloads/` (git ignores it).
  Never commit a paper's PDF.
- Don't use Sci-Hub. Never call `download_scihub`, and always pass
  `use_scihub: false` to `download_with_fallback`, which otherwise tries
  Sci-Hub by default. When a paper is paywalled, tell Arra, who can get it
  through ITB's library access, and work from the abstract until then.

## Research trail

`research/` records why the thesis is shaped the way it is: decisions,
checked findings, proposals and open questions, one file per topic. Rules
and the entry format are in `research/README.md`; topics and keywords are in
`research/glossary.md`. When a session makes a choice or checks a fact that
shapes the thesis, add an entry in the same commit. Only use glossary terms
as topics or keywords. Ask Arra before adding or renaming a term, then put it
in the glossary in that commit.
Every such commit message includes a `Trail:` line naming each ID it touched,
one by one (format in `research/README.md`), so git history is the changelog.

## How changes land

- **Commit and push to `main` after every piece of progress.** No branch, no
  PR: this keeps unsaved progress to a minimum. A piece of progress is a
  finding, a chapter plan, a literature pass, a drafted or revised section,
  or an edit Arra asked for. Don't batch several into one commit, and don't
  end a turn with uncommitted or unpushed work.
- Stay on `main`, and keep local `main` identical to `origin/main`: run `git fetch`
  and `git pull --ff-only origin main` at the start of every session and before
  every commit, and check after each push that `git status -sb` shows no ahead
  or behind count. Don't leave work on other branches.
- Before each commit: `make` (lint, build) and `make style` both pass. Then
  `git pull --ff-only origin main`, commit, `git push origin main`. Never
  force-push, never rewrite or delete `main`.
- Commit titles use conventional commits with the thesis area as scope, e.g.
  `feat(lit-review): map studies on X`, `docs(ch2): plan method chapter`,
  `chore: update ARS plugin`. `git log` reads as the list of progress.
- Commit bodies carry the record of each piece of progress:
  - **Found or decided:** what the thesis now knows or has chosen, in plain
    words. A reader of `git log` should get the progress from this alone.
  - **Changed:** which chapters, sections or trail files changed, at the
    level of "drafted Bab II.1–II.3", not a file list.
  - **Trail:** every `research/` ID touched, one by one, or `Trail: none`.
  - **AI:** what AI did in this commit, or `none`. This is the record for the
    thesis's AI-use statement later.
  - **ARS:** whether ARS was used, in one of the three forms below.
- Every commit that changes `thesis/` or `research/` has an `ARS:` line, so
  work done without ARS always shows:
  - `ARS: academic-paper, revision`: the ARS skill and mode that did the work.
  - `ARS: small edit`: a direct edit that "Working with Arra" allows.
  - `ARS: not used, <reason>`: ARS should have been used but wasn't. Tell Arra
    too.

  A git hook refuses a commit without the line, and CI checks it again after
  the push. When Claude commits, the hook also checks that this session really
  called the skill the line names. If the hook refuses, make the line true:
  never skip the hook with `--no-verify`, and never write `small edit` for
  larger work. `scripts/check_setup.py` turns the hook on. Claude Code runs it
  by itself; other agents run it once in each new copy of the repo.
- If a push is rejected (for example by a branch ruleset), say so plainly
  and keep the commit locally. Don't work around it with a PR or another
  branch unless Arra asks.
