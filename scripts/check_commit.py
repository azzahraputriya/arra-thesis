#!/usr/bin/env python3
"""Check that a commit to the thesis or its research trail says whether ARS was used.

Usage:
  python3 scripts/check_commit.py --message FILE   the commit being made (.githooks/commit-msg)
  python3 scripts/check_commit.py --range A..B     commits already made (CI)

A commit that changes a file in thesis/ or research/ needs one of these lines:

  ARS: academic-paper, revision     the ARS skill and its mode
  ARS: small edit                   a direct edit that AGENTS.md allows
  ARS: not used, <reason>           ARS should have been used but wasn't

When Claude makes the commit, a line that names an ARS skill is also compared
with Claude's own record of the session: the skill must really have been
called there. Other agents keep no record this script can read, and CI sees
only the message, so there the line is taken at its word.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SKILLS = ("academic-paper", "academic-paper-reviewer", "academic-pipeline", "deep-research", "sr-screener")
COVERED = ("thesis/", "research/")
ARS_LINE = re.compile(r"^ARS:[ \t]*(.*?)[ \t]*$", re.M)
USED = re.compile(r"([a-z-]+), *(\S.*)")
NOT_USED = re.compile(r"not used, *\S.*")
HELP = """Add one of these lines to the commit message:
  ARS: <skill>, <mode>      ARS was used, e.g. "ARS: academic-paper, revision"
  ARS: small edit           a direct edit that AGENTS.md allows
  ARS: not used, <reason>   ARS should have been used but wasn't"""


def git(*args):
    done = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if done.returncode:
        sys.exit(f"check_commit: git {' '.join(args)} failed: {done.stderr.strip()}")
    return done.stdout


def is_covered(paths):
    return any(path.startswith(COVERED) for path in paths)


def check_message(message):
    """Return (problem or None, the ARS skills the message names)."""
    values = ARS_LINE.findall(message)
    if not values:
        return "the message has no `ARS:` line.", []
    skills = []
    for value in values:
        used = USED.fullmatch(value)
        if value == "small edit" or NOT_USED.fullmatch(value):
            continue
        if not used or used.group(1) not in SKILLS:
            return f"`ARS: {value}` is not a form this repo knows. Skills: {', '.join(SKILLS)}.", []
        skills.append(used.group(1))
    return None, skills


def session_records():
    """Claude's records of the current session and its subagents; empty when not found."""
    session = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not re.fullmatch(r"[\w-]+", session):
        return []
    projects = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"
    return [*projects.glob(f"*/{session}.jsonl"), *projects.glob(f"*/{session}/subagents/**/*.jsonl")]


def skills_called(records):
    """ARS skills these records show were called, leaving out calls that failed."""
    calls, failed = {}, set()
    for record in records:
        with open(record, encoding="utf-8", errors="replace") as lines:
            for line in lines:
                if '"tool_use"' not in line and '"tool_result"' not in line:
                    continue
                try:
                    content = json.loads(line)["message"]["content"]
                except (ValueError, KeyError, TypeError):
                    continue
                for block in content if isinstance(content, list) else []:
                    if not isinstance(block, dict):
                        continue
                    if block.get("type") == "tool_use" and block.get("name") == "Skill":
                        plugin, _, skill = str(block.get("input", {}).get("skill", "")).partition(":")
                        if plugin == "academic-research-skills":
                            calls[block.get("id")] = skill
                    elif block.get("type") == "tool_result" and block.get("is_error"):
                        failed.add(block.get("tool_use_id"))
    return {skill for call, skill in calls.items() if call not in failed}


def check_new_commit(message_file):
    if not is_covered(git("diff", "--cached", "--name-only", "--no-renames", "-z").split("\0")):
        return None
    if Path(git("rev-parse", "--git-path", "MERGE_HEAD").strip()).exists():
        return None  # a merge brings in commits that were checked on their own
    problem, skills = check_message(Path(message_file).read_text(encoding="utf-8", errors="replace"))
    if problem or not skills or not os.environ.get("CLAUDECODE"):
        return problem
    records = session_records()
    if not records:
        print("check_commit: Claude's record of this session was not found, so the ARS line was not verified.",
              file=sys.stderr)
        return None
    missing = sorted(set(skills) - skills_called(records))
    if missing:
        return (f"the message says ARS was used, but this session never called {', '.join(missing)}. "
                "Use the skill before you commit, or say what really happened.")
    return None


def check_range(commits):
    problems = []
    for commit in git("rev-list", "--no-merges", "--reverse", commits).split():
        paths = git("diff-tree", "--root", "--no-commit-id", "--name-only", "--no-renames", "-r", "-z", commit)
        if is_covered(paths.split("\0")):
            problem, _ = check_message(git("log", "-1", "--format=%B", commit))
            if problem:
                problems.append(f"{commit[:7]}: {problem}")
    return "\n".join(problems) or None


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--message", metavar="FILE")
    source.add_argument("--range", metavar="A..B")
    args = parser.parse_args()
    problem = check_new_commit(args.message) if args.message else check_range(args.range)
    if problem:
        sys.exit(f"ARS check failed: {problem}\n{HELP}")


if __name__ == "__main__":
    main()
