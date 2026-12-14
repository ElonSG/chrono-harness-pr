"""Exercise chrono-pr's release configuration with the Rust command boundary mocked."""
from pathlib import Path
import os
import platform
import runpy
import sys
import unittest
from unittest.mock import patch


class ReleasePlan(unittest.TestCase):
    def test_source_release_commands_use_the_repository_verifier(self):
        directory = Path(__file__).resolve().parent
        for command in ("plan", "publish"):
            with self.subTest(command=command), patch.object(os, "execvp") as execute:
                runpy.run_path(str(directory / f"{command}.py"), run_name="__main__")
                execute.assert_called_once_with("mise", [
                    "mise", "-C", str(directory), "exec", "--",
                    "env", "-C", os.getcwd(), "chrono-host-release",
                    f"{command}-template-release",
                ])

    def test_dev_check_selects_the_host_binary_preview(self):
        directory = Path(__file__).resolve().parent
        sys.path.insert(0, str(directory / "python" / (sys.platform + "-" + platform.machine())))
        import pr_release
        pr_release.verify(self, directory.parents[1])


if __name__ == "__main__":
    unittest.main()
