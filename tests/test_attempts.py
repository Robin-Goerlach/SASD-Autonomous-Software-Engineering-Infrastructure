"""Exercise durable intent and interruption without starting a worker."""

import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from datetime import datetime, timedelta, timezone

from asei.sdm.attempts import AttemptStore
from asei.sdm.authorization import AuthorizationStore
from asei.sdm.store import APPLICATION_ID, StoreError
from test_store import specification


class AttemptTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "state.sqlite"
        self.store = AttemptStore(self.path)
        self.store.initialize()

    def ready_fixture(self):
        job_id = self.store.register(specification())
        AuthorizationStore(self.path).approve(
            job_id, 0, "reference-only", "test", "operator", "reviewer",
            datetime.now(timezone.utc) + timedelta(hours=1),
        )
        return job_id

    def test_created_job_cannot_reserve_attempt(self):
        job_id = self.store.register(specification())
        with self.assertRaises(StoreError):
            self.store.record_intent(job_id, 1, "test", "operator")
        self.assertEqual(self.store.unresolved(), [])

    def test_stale_version_is_rejected(self):
        job_id = self.ready_fixture()
        with self.assertRaises(StoreError):
            self.store.record_intent(job_id, 9, "test", "operator")
        self.assertEqual(self.store.unresolved(), [])

    def test_intent_survives_reopen_and_blocks_other_jobs(self):
        job_id = self.ready_fixture()
        other = self.ready_fixture()
        attempt = self.store.record_intent(job_id, 1, "test", "operator")
        reopened = AttemptStore(self.path)
        self.assertEqual(reopened.unresolved()[0]["attempt_id"], attempt)
        self.assertEqual(reopened.get(job_id)["state"], "READY")
        self.assertEqual(reopened.get(job_id)["state_version"], 2)
        with self.assertRaises(StoreError):
            reopened.record_intent(other, 1, "test", "operator")

    def test_recovery_is_persistent_and_does_not_unlock(self):
        job_id = self.ready_fixture()
        attempt = self.store.record_intent(job_id, 1, "test", "operator")
        self.store.mark_recovery_required(attempt, "reviewer", "manager interrupted")
        reopened = AttemptStore(self.path)
        reopened.mark_recovery_required(attempt, "other", "repeated call")
        self.assertEqual(reopened.get(job_id)["state"], "RECOVERY_REQUIRED")
        self.assertEqual(reopened.get(job_id)["state_version"], 3)
        self.assertEqual(reopened.unresolved()[0]["recovery_reason"], "manager interrupted")
        with self.assertRaises(StoreError):
            reopened.record_intent(self.ready_fixture(), 1, "test", "operator")

    def test_competing_writers_only_one_reserves(self):
        jobs = [self.ready_fixture(), self.ready_fixture()]

        def reserve(job_id):
            try:
                return AttemptStore(self.path).record_intent(job_id, 1, "test", "operator")
            except StoreError:
                return None

        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(reserve, jobs))
        self.assertEqual(sum(value is not None for value in results), 1)
        self.assertEqual(len(self.store.unresolved()), 1)

    def test_migration_preserves_existing_job(self):
        path = self.path.with_name("legacy.sqlite")
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("""CREATE TABLE jobs (job_id TEXT PRIMARY KEY NOT NULL,
                spec_revision INTEGER NOT NULL CHECK (spec_revision = 1),
                specification TEXT NOT NULL, created_at TEXT NOT NULL,
                state TEXT NOT NULL CHECK (state = 'CREATED'))""")
            db.execute("INSERT INTO jobs VALUES ('old', 1, '{}', 'time', 'CREATED')")
            db.execute(f"PRAGMA application_id = {APPLICATION_ID}")
            db.execute("PRAGMA user_version = 1")
        store = AttemptStore(path)
        store.initialize()
        self.assertEqual(store.get("old")["specification"], {})
        self.assertEqual(store.get("old")["state_version"], 0)
        self.assertEqual(store.unresolved(), [])
        store.initialize()
        self.assertEqual(store.get("old")["state"], "CREATED")

    def test_unknown_attempt_does_not_change_state(self):
        job_id = self.ready_fixture()
        with self.assertRaises(StoreError):
            self.store.mark_recovery_required("missing", "operator", "unknown")
        self.assertEqual(self.store.get(job_id)["state_version"], 1)


if __name__ == "__main__":
    unittest.main()
