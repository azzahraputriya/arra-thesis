---
name: academic-paper-reviewer
description: "Academic Research Skills (ARS). Simulated peer review, methodology critique and re-review of a draft. Simulasi penguji dan telaah draf skripsi."
---

From the repository root, run `python3 scripts/check_setup.py --ars-skill academic-paper-reviewer`.
Read the entire SKILL.md at the returned path before starting. Its directory
is the skill directory and the parent of that directory is the ARS plugin
root. Resolve all ARS references there. Follow the installed workflow with
all stages and checkpoints, applying the thesis rules in AGENTS.md.

If lookup fails, run `python3 scripts/check_setup.py` and retry the lookup.
If still unavailable, report the problem and stop before doing ARS work.
