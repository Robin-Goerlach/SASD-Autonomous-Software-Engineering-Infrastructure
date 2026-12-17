"""Exercise the local CLI in separate unprivileged Python processes."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from asei.sdm.authorization import AuthorizationStore
from asei.sdm.execution import run_command
from asei.sdm.observations import ObservationStore
from test_store import specification


class CliTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.db = self.root / "state.sqlite"
        self.spec = self.root / "job.json"
        self.spec.write_text(json.dumps(specification()), encoding="utf-8")
        self.src = str(Path(__file__).resolve().parents[1] / "src")

    def cli(self, *args, database=None):
        return subprocess.run(
            [sys.executable, "-m", "asei.sdm.cli", "--database",
             str(database or self.db), *args],
            env={"PYTHONPATH": self.src, "PYTHONDONTWRITEBYTECODE": "1"},
            capture_output=True, text=True, timeout=5,
        )

    def success(self, *args):
        result = self.cli(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        return json.loads(result.stdout)

    def submit(self):
        self.success("init")
        return self.success("submit", str(self.spec))["job_id"]

    def test_init_submit_list_status_and_report(self):
        job = self.submit()
        self.assertEqual(self.db.stat().st_mode & 0o777, 0o600)
        self.assertEqual(self.success("init")["schema_version"], 7)
        overview = self.success("list")
        self.assertFalse(overview["dispatch_enabled"])
        self.assertEqual(overview["jobs"][0]["job_id"], job)
        self.assertEqual(self.success("status", job)["approval_status"], "MISSING")
        report = self.success("report", job)
        self.assertEqual(report["job"]["state"], "CREATED")
        self.assertEqual(report["attempts"], [])
        self.assertNotIn("objective", report["job"])

    def test_read_only_commands_do_not_create_database(self):
        for args in (("list",), ("status", "unknown"), ("report", "unknown")):
            result = self.cli(*args)
            self.assertEqual(result.returncode, 1)
            self.assertFalse(self.db.exists())

    def test_unknown_job_has_distinct_exit_status(self):
        self.success("init")
        result = self.cli("status", "unknown")
        self.assertEqual(result.returncode, 3)
        self.assertEqual(result.stdout, "")

    def test_bad_specifications_never_register(self):
        self.success("init")
        for content in (b'{"project_id":"a","project_id":"b"}', b'[]', b'\xff',
                        b'x' * 65537, json.dumps({**specification(), "extra": 1}).encode()):
            with self.subTest(length=len(content)):
                self.spec.write_bytes(content)
                self.assertEqual(self.cli("submit", str(self.spec)).returncode, 1)
        self.assertEqual(self.success("list")["jobs"], [])

    def test_fifo_specification_is_refused_without_blocking(self):
        self.success("init")
        self.spec.unlink()
        os.mkfifo(self.spec)
        self.assertEqual(self.cli("submit", str(self.spec)).returncode, 1)

    def test_insecure_paths_are_refused(self):
        self.root.chmod(0o755)
        try:
            self.assertEqual(self.cli("init").returncode, 1)
        finally:
            self.root.chmod(0o700)
        self.success("init")
        self.db.chmod(0o644)
        self.assertEqual(self.cli("list").returncode, 1)
        self.db.chmod(0o600)
        alias = self.root / "alias.sqlite"
        alias.symlink_to(self.db)
        self.assertEqual(self.cli("list", database=alias).returncode, 1)
        alias.unlink()
        os.link(self.db, alias)
        self.assertEqual(self.cli("list").returncode, 1)

    def test_no_execution_or_approval_commands(self):
        self.success("init")
        for command in ("run", "approve", "cancel", "reconcile"):
            self.assertEqual(self.cli(command).returncode, 2)
        self.assertEqual(self.success("list")["jobs"], [])

    def test_report_retains_barrier_and_observation_after_revocation(self):
        job = self.submit()
        auth = AuthorizationStore(self.db)
        auth.approve(job, 0, "reference-only", "test", "worker", "owner",
                     datetime.now(timezone.utc) + timedelta(hours=1))
        store = ObservationStore(self.db)
        attempt = store.record_intent(job, 1, "test", "worker")
        result = run_command([sys.executable, "-I", "-S", "-c", "print('private-marker')"],
                             str(self.root), {}, 3)
        store.record_result(attempt, 2, "worker", result)
        auth.revoke(job, "owner", "private-reason")
        report = self.success("report", job)
        self.assertEqual(report["approval_status"], "REVOKED")
        self.assertEqual(report["unresolved_attempts"], 1)
        self.assertEqual(report["job"]["state"], "RECOVERY_REQUIRED")
        self.assertEqual(report["attempts"][0]["observation"]["returncode"], 0)
        self.assertEqual(report["attempts"][0]["observation"]["stdin_status"], "NOT_REQUESTED")
        self.assertNotIn("private-marker", json.dumps(report))
        self.assertNotIn("private-reason", json.dumps(report))
        self.assertFalse(report["dispatch_enabled"])


if __name__ == "__main__":
    unittest.main()
