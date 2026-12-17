"""Exercise preflight interpretation with synthetic kernel observations."""

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "tools/check_reference_host.py"
SPEC = importlib.util.spec_from_file_location("check_reference_host", SCRIPT)
host = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(host)


class ReferenceHostTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name)
        self.proc = self.base / "proc"
        self.cgroup = self.base / "cgroup"
        (self.proc / "1").mkdir(parents=True)
        (self.proc / "self").mkdir()
        self.cgroup.mkdir()
        (self.proc / "1/comm").write_text("systemd\n")
        (self.proc / "self/cgroup").write_text("0::/private-account-name\n")
        (self.cgroup / "cgroup.controllers").write_text("cpu memory pids io\n")
        self.mount("rw", "rw")

    def mount(self, mount_options, super_options):
        (self.proc / "self/mountinfo").write_text(
            f"10 9 0:25 / /sys/fs/cgroup {mount_options} - cgroup2 none {super_options}\n")

    def assess(self, uid=1000, system="Linux", missing=()):
        with patch.object(host.os, "geteuid", return_value=uid), \
             patch.object(host.platform, "system", return_value=system), \
             patch.object(host.shutil, "which", side_effect=lambda name: None if name in missing else "/usr/bin/" + name):
            return host.assess(self.proc, self.cgroup)

    def test_candidate_prerequisites_never_enable_dispatch(self):
        report = self.assess()
        self.assertEqual(report["candidate_backend_blockers"], [])
        self.assertFalse(report["containment_verified"])
        self.assertFalse(report["codex_interface_verified"])
        self.assertFalse(report["dispatch_enabled"])
        self.assertNotIn("private-account-name", json.dumps(report))

    def test_read_only_mount_or_superblock_blocks_candidate(self):
        for options in (("ro,nosuid", "rw"), ("rw", "ro")):
            with self.subTest(options=options):
                self.mount(*options)
                report = self.assess()
                self.assertEqual(report["cgroup_mount_mode"], "READ_ONLY")
                self.assertIn("CGROUP_V2_WRITE_PREREQUISITE_NOT_ESTABLISHED", report["candidate_backend_blockers"])

    def test_unknown_kernel_observations_are_not_success(self):
        (self.proc / "self/mountinfo").unlink()
        (self.proc / "self/cgroup").unlink()
        (self.cgroup / "cgroup.controllers").unlink()
        report = self.assess()
        self.assertEqual(report["cgroup_mount_mode"], "UNKNOWN")
        self.assertIsNone(report["cgroup_v2_membership"])
        self.assertIsNone(report["cgroup_controllers"])
        self.assertIn("RESOURCE_CONTROLLERS_NOT_ESTABLISHED", report["candidate_backend_blockers"])

    def test_ambiguous_mount_is_unknown(self):
        path = self.proc / "self/mountinfo"
        path.write_text(path.read_text() * 2)
        self.assertEqual(self.assess()["cgroup_mount_mode"], "UNKNOWN")

    def test_missing_tools_root_and_non_systemd(self):
        (self.proc / "1/comm").write_text("supervisord\n")
        report = self.assess(uid=0, missing=("codex", "systemd-run"))
        self.assertIn("NON_ROOT_OPERATOR_REQUIRED", report["candidate_backend_blockers"])
        self.assertIn("SYSTEMD_BACKEND_NOT_ESTABLISHED", report["candidate_backend_blockers"])
        self.assertIn("CODEX_NOT_FOUND_ON_PATH", report["candidate_backend_blockers"])

    def test_oversized_and_invalid_observations_are_unknown(self):
        path = self.base / "input"
        path.write_bytes(b"abcde")
        self.assertIsNone(host._read_text(path, 4))
        path.write_bytes(b"\xff")
        self.assertIsNone(host._read_text(path))

    def test_actual_cli_is_read_only_and_returns_json(self):
        # The real script does not invoke PATH tools, even if they exist.
        trap = self.base / "codex"
        marker = self.base / "executed"
        trap.write_text(f'#!/bin/sh\nprintf ran > "{marker}"\nexit 99\n')
        trap.chmod(0o700)
        result = subprocess.run([sys.executable, "-I", "-B", str(SCRIPT)],
                                env={"PATH": str(self.base)}, capture_output=True,
                                text=True, timeout=5, check=True)
        report = json.loads(result.stdout)
        self.assertTrue(report["codex_on_path"])
        self.assertFalse(report["dispatch_enabled"])
        self.assertEqual(result.stderr, "")
        self.assertFalse(marker.exists())


if __name__ == "__main__":
    unittest.main()
