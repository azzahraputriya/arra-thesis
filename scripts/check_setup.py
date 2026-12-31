#!/usr/bin/env python3
"""Make sure the tools this thesis depends on are installed on this machine.

Usage: python3 scripts/check_setup.py

Claude Code runs this at the start of every session (the SessionStart hook in
.claude/settings.json). The settings file only asks for the ARS plugin: Claude
Code installs it after someone accepts a prompt, and T3 Code never shows that
prompt. Each Claude account on a machine also keeps its own plugins. So this
script installs ARS when the current account doesn't have it.

It also turns on the git hooks in .githooks/, which git leaves off in a new copy
of a repo. They check that each thesis commit says whether ARS was used.

It prints nothing when all is well. Otherwise it prints what the agent must
know. It always exits 0, so a failed install never blocks a session.
"""
import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "Imbad0202/academic-research-skills"
PLUGIN = "academic-research-skills@academic-research-skills"


def claude(*args):
    """Run a `claude plugin` command in the repo; return (ok, output)."""
    exe = os.environ.get("CLAUDE_CODE_EXECPATH") or shutil.which("claude")
    if not exe:
        return False, "the `claude` command was not found"
    try:
        done = subprocess.run(
            [exe, "plugin", *args], cwd=ROOT, stdin=subprocess.DEVNULL,
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=80,
        )
    except (OSError, subprocess.TimeoutExpired) as err:
        return False, str(err)
    return done.returncode == 0, (done.stdout if done.returncode == 0 else done.stdout + done.stderr).strip()


def ars_path():
    """Where ARS is installed for this account and repo, or None."""
    ok, out = claude("list", "--json")
    if not ok:
        return None
    try:
        plugins = json.loads(out)
    except ValueError:
        return None
    for plugin in plugins:
        if plugin.get("id") == PLUGIN and plugin.get("enabled"):
            return plugin.get("installPath")
    return None


def check_ars():
    if ars_path():
        return None
    ok, out = claude("marketplace", "add", REPO, "--scope", "project")
    if ok:
        ok, out = claude("install", PLUGIN, "--scope", "project")
    path = ars_path() if ok else None
    if path:
        return (
            "The ARS plugin was missing and has just been installed. Tell the user in one line. If the "
            "`academic-research-skills:` skills are not in your list yet, ask the user to start a new "
            f"thread before any work that AGENTS.md sends through ARS. Installed at {path}."
        )
    return (
        "The ARS plugin is missing and could not be installed. Tell the user now, and don't do work "
        f"that AGENTS.md sends through ARS without it. The error was: {out[-600:]}"
    )


def check_paper_search():
    if shutil.which("paper-search-mcp"):
        return None
    return (
        "`paper-search-mcp` is not installed, so the paper search that AGENTS.md requires won't work. "
        "Set it up as README.md, 'Paper search', describes before any literature search."
    )


def check_git_hooks():
    def config(*args):
        return subprocess.run(["git", "config", *args], cwd=ROOT, capture_output=True, text=True)

    current = config("--get", "core.hooksPath").stdout.strip()
    if current == ".githooks":
        return None
    if not current and config("core.hooksPath", ".githooks").returncode == 0:
        return None
    return (
        "The git hook that checks the `ARS:` line of a commit is off "
        f"(core.hooksPath is {current or 'not set and could not be changed'}). Tell the user. Until it is "
        "fixed, run `python3 scripts/check_commit.py --range origin/main..HEAD` before each push."
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ars-skill", help="Print the installed SKILL.md path for Codex")
    args = parser.parse_args()
    if args.ars_skill is not None:
        name = args.ars_skill
        root = ars_path()
        if root and name and Path(name).name == name and name != "..":
            skill = Path(root) / name / "SKILL.md"
            if skill.is_file():
                print(skill)
                return
        parser.error(f"ARS skill unavailable: {name}")

    problems = [message for message in (check_git_hooks(), check_ars(), check_paper_search()) if message]
    if problems:
        print("arra-thesis setup check:\n- " + "\n- ".join(problems))


if __name__ == "__main__":
    main()
