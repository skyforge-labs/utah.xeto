"""Regression checks for compiler errors that may return exit status zero."""
import importlib.util
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("utah_build", Path(__file__).parents[1] / "scripts/build.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class CompilerFailures(unittest.TestCase):
    @patch.object(build.shutil, "which", return_value="java")
    @patch.object(build.subprocess, "run")
    def test_error_with_zero_exit_is_rejected(self, run, which):
        run.return_value = subprocess.CompletedProcess([], 0, "❌ ERROR: could not compile utah.ahu\n")
        with self.assertRaises(RuntimeError):
            build.run_xeto(Path("runtime"), Path("work"), "build", "utah.ahu")

    @patch.object(build.shutil, "which", return_value="java")
    @patch.object(build.subprocess, "run")
    def test_runtime_boot_failure_is_rejected(self, run, which):
        run.return_value = subprocess.CompletedProcess([], 1, "Cannot boot\n")
        with self.assertRaises(RuntimeError):
            build.run_xeto(Path("runtime"), Path("work"), "dump", "utah")


class ReleaseChecks(unittest.TestCase):
    def test_commercial_notice_blocks_package(self):
        with build.tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "utah.terminal/attrs.flows.xeto"
            path.parent.mkdir()
            path.write_text("// Commercial\n")
            with self.assertRaisesRegex(RuntimeError, "attrs.flows"):
                build.check_notices(root)

    def test_preview_metadata(self):
        root = build.ROOT
        for lib in build.LIBS:
            text = (root / lib / "lib.xeto").read_text(encoding="utf-8")
            self.assertIn('version: BuildVar "utah.version"', text)
            self.assertIn('license: BuildVar "utah.license"', text)
        self.assertTrue((root / "POINT-NAMING.md").is_file())
