"""Tests for check_commit.py: real commits in a temporary repo, through the real hook."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class CommitCheck(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo, self.config = Path(tmp.name) / "repo", Path(tmp.name) / "config"
        self.records = self.config / "projects" / "some-project"
        self.records.mkdir(parents=True)
        # Drop variables of the git command or Claude session running these tests.
        self.env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "CLAUDE"))}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        for name in ("AUTHOR", "COMMITTER"):
            self.env.update({f"GIT_{name}_NAME": "t", f"GIT_{name}_EMAIL": "t@example.com"})
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True, env=self.env)
        (self.repo / "scripts").mkdir()
        shutil.copy(ROOT / "scripts/check_commit.py", self.repo / "scripts")
        shutil.copytree(ROOT / ".githooks", self.repo / ".githooks")
        self.git("add", ".")
        self.git("commit", "-qm", "start")
        self.git("config", "core.hooksPath", ".githooks")

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.repo, env=self.env, capture_output=True, text=True)

    def commit(self, message, path="thesis/chapters/01-a.tex", *flags):
        file = self.repo / path
        file.parent.mkdir(parents=True, exist_ok=True)
        with file.open("a", encoding="utf-8") as out:
            out.write("x\n")
        self.git("add", ".")
        return self.git("commit", "-m", message, *flags)

    def as_claude(self, *blocks, record="s1.jsonl"):
        self.env.update(CLAUDECODE="1", CLAUDE_CODE_SESSION_ID="s1", CLAUDE_CONFIG_DIR=str(self.config))
        path = self.records / record
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps({"message": {"content": [b]}}) + "\n" for b in blocks), encoding="utf-8")

    def call(self, skill):
        return {"type": "tool_use", "id": "t1", "name": "Skill",
                "input": {"skill": f"academic-research-skills:{skill}"}}

    def assertRefused(self, done, text):
        self.assertNotEqual(done.returncode, 0)
        self.assertIn(text, done.stderr)

    def assertAccepted(self, done):
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_thesis_and_research_need_the_line(self):
        self.assertRefused(self.commit("feat: a"), "no `ARS:` line")
        self.assertRefused(self.commit("docs: a", "research/soil.md"), "no `ARS:` line")

    def test_other_files_do_not(self):
        self.assertAccepted(self.commit("chore: a", "scripts/x.py"))

    def test_deleting_or_moving_a_file_out_of_the_thesis_needs_it(self):
        self.assertAccepted(self.commit("a\n\nARS: small edit"))
        self.git("mv", "thesis/chapters/01-a.tex", "old.tex")
        self.assertRefused(self.git("commit", "-m", "move"), "no `ARS:` line")

    def test_every_documented_form_is_accepted(self):
        for value in ("academic-paper, revision", "small edit", "not used, ARS was not installed"):
            self.assertAccepted(self.commit(f"a\n\nARS: {value}\n\nCo-Authored-By: x"))

    def test_vague_forms_are_refused(self):
        for value in ("", "yes", "not used", "not used,", "academic-paper", "academic-writer, revision"):
            self.assertRefused(self.commit(f"a\n\nARS: {value}"), "ARS check failed")

    def test_claude_must_have_called_the_skill_it_names(self):
        self.as_claude(self.call("deep-research"))
        self.assertRefused(self.commit("a\n\nARS: academic-paper, revision"), "never called academic-paper")
        self.assertAccepted(self.commit("a\n\nARS: deep-research, lit-review"))

    def test_mentioning_a_skill_is_not_calling_it(self):
        self.as_claude({"type": "text", "text": json.dumps(self.call("academic-paper"))})
        self.assertRefused(self.commit("a\n\nARS: academic-paper, plan"), "never called")

    def test_a_failed_call_does_not_count(self):
        self.as_claude(self.call("academic-paper"),
                       {"type": "tool_result", "tool_use_id": "t1", "is_error": True, "content": "no"})
        self.assertRefused(self.commit("a\n\nARS: academic-paper, plan"), "never called")

    def test_a_subagents_call_counts(self):
        self.as_claude()
        self.as_claude(self.call("academic-paper"), record="s1/subagents/agent-1.jsonl")
        self.assertAccepted(self.commit("a\n\nARS: academic-paper, plan"))

    def test_a_missing_record_warns_but_does_not_block(self):
        self.as_claude()
        self.env["CLAUDE_CODE_SESSION_ID"] = "gone"
        done = self.commit("a\n\nARS: academic-paper, plan")
        self.assertAccepted(done)
        self.assertIn("not verified", done.stderr)

    def test_ci_finds_a_commit_that_skipped_the_hook(self):
        def ci():
            return subprocess.run([sys.executable, "scripts/check_commit.py", "--range", "HEAD~2..HEAD"],
                                  cwd=self.repo, env=self.env, capture_output=True, text=True)
        self.commit("a\n\nARS: small edit")
        self.commit("chore: b", "scripts/x.py")
        self.assertAccepted(ci())
        self.commit("feat: skipped", "thesis/main.tex", "--no-verify")
        self.assertRefused(ci(), "no `ARS:` line")


if __name__ == "__main__":
    unittest.main()
