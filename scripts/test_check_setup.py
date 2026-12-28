"""Tests for check_setup.py, with a fake `claude plugin` command."""
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_setup  # noqa: E402

INSTALLED = json.dumps([{"id": check_setup.PLUGIN, "enabled": True, "installPath": "/x/ars"}])


class CheckArs(unittest.TestCase):
    def run_with(self, *answers):
        with mock.patch.object(check_setup, "claude", side_effect=answers) as fake:
            return check_setup.check_ars(), [call.args[0] for call in fake.call_args_list]

    def test_installed_is_silent_and_changes_nothing(self):
        self.assertEqual(self.run_with((True, INSTALLED)), (None, ["list"]))

    def test_missing_is_installed_and_reported(self):
        message, calls = self.run_with((True, "[]"), (True, ""), (True, ""), (True, INSTALLED))
        self.assertEqual(calls, ["list", "marketplace", "install", "list"])
        self.assertIn("just been installed", message)
        self.assertIn("/x/ars", message)

    def test_disabled_counts_as_missing(self):
        off = json.dumps([{"id": check_setup.PLUGIN, "enabled": False}])
        _, calls = self.run_with((True, off), (True, ""), (True, ""), (True, INSTALLED))
        self.assertIn("install", calls)

    def test_failed_install_is_reported_with_its_error(self):
        message, calls = self.run_with((True, "[]"), (False, "no network"))
        self.assertEqual(calls, ["list", "marketplace"])
        self.assertIn("could not be installed", message)
        self.assertIn("no network", message)

    def test_install_that_did_not_take_is_not_reported_as_done(self):
        message, _ = self.run_with((True, "[]"), (True, ""), (True, ""), (True, "[]"))
        self.assertIn("could not be installed", message)


if __name__ == "__main__":
    unittest.main()
