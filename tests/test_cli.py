import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "src" / "main.py"


def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        check=False,
        capture_output=True,
        text=True,
    )


class HelpTests(unittest.TestCase):
    def test_no_arguments_keep_the_welcome_banner(self):
        result = run_cli()
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Welcome to Forge CLI!\nBuild. Learn. Share.\n")
        self.assertEqual(result.stderr, "")

    def test_help_command_and_flags_list_commands(self):
        for arg in ("help", "--help", "-h"):
            with self.subTest(arg=arg):
                result = run_cli(arg)
                self.assertEqual(result.returncode, 0)
                self.assertEqual(result.stderr, "")
                self.assertIn("usage:", result.stdout)
                self.assertRegex(
                    result.stdout, r"(?m)^\s+help\s+Show available commands"
                )

    def test_unknown_command_reports_usage(self):
        result = run_cli("no-such-command")
        self.assertEqual(result.returncode, 2)
        self.assertIn("no-such-command", result.stderr)
        self.assertEqual(result.stdout, "")
