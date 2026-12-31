---
name: sr-screener
description: "Academic Research Skills (ARS). Screen studies for systematic, scoping and rapid reviews using eligibility criteria. Seleksi artikel berdasarkan kriteria inklusi dan eksklusi."
---

From the repository root, run `python3 scripts/check_setup.py --ars-skill sr-screener`.
Read the entire SKILL.md at the returned path before starting. Its directory
is the skill directory and the parent of that directory is the ARS plugin
root. Resolve all ARS references there. Follow the installed workflow with
all stages and checkpoints, applying the thesis rules in AGENTS.md.

If lookup fails, run `python3 scripts/check_setup.py` and retry the lookup.
If still unavailable, report the problem and stop before doing ARS work.
