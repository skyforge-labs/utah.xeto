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
            text = (build.SRC / lib / "lib.xeto").read_text(encoding="utf-8")
            self.assertIn('version: BuildVar "utah.version"', text)
            self.assertIn('license: BuildVar "utah.license"', text)
        self.assertTrue((root / "POINT-NAMING.md").is_file())

    def test_github_release_tree(self):
        directories = {p.name for p in build.SRC.iterdir() if p.is_dir()}
        self.assertEqual(directories, set(build.LIBS))
        self.assertTrue((build.SRC / "xeto-build.props").is_file())
        for lib in build.LIBS:
            files = list((build.SRC / lib).iterdir())
            self.assertFalse(any(f.is_dir() for f in files), "GitHub fetch reads direct blobs only")
            if lib != "utah":
                self.assertIn('lib: "utah", versions: BuildVar "utah.version"',
                              (build.SRC / lib / "lib.xeto").read_text(encoding="utf-8"))

    def test_preview_version_matches_installer(self):
        version = (build.ROOT / ".github/preview-version").read_text().strip()
        if version:
            self.assertRegex(version, r"^\d+\.\d+\.\d+$")
            self.assertIn("utah.version=" + version,
                          (build.SRC / "xeto-build.props").read_text().splitlines())
