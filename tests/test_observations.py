"""Test real executor observations and durable, fail-closed storage."""

import sqlite3
import sys
import tempfile
import unittest
from contextlib import closing
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

from asei.sdm.authorization import AuthorizationStore
from asei.sdm.execution import run_command
from asei.sdm.observations import ObservationStore
from asei.sdm.store import StoreError
from test_store import specification


class ObservationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.cwd = directory.name
        self.path = Path(self.cwd) / 'state.sqlite'
        self.store = ObservationStore(self.path)
        self.store.initialize()
        self.job = self.store.register(specification())
        AuthorizationStore(self.path).approve(
            self.job, 0, 'reference-only', 'test', 'worker', 'owner',
            datetime.now(timezone.utc) + timedelta(hours=1))
        self.attempt = self.store.record_intent(self.job, 1, 'test', 'worker')

    def run_child(self, code="print('synthetic-secret-marker')"):
        return run_command([str(Path(sys.executable).resolve()), '-I', '-S', '-c', code],
                           self.cwd, {}, 3)

    def record(self, result, version=2, observer='worker'):
        self.store.record_result(self.attempt, version, observer, result)

    def test_real_exit_persists_metadata_not_raw_output(self):
        result = self.run_child()
        self.record(result)
        reopened = ObservationStore(self.path)
        row = reopened.get_result(self.attempt)
        self.assertEqual(row['returncode'], 0)
        self.assertEqual(row['stdout_retained'], len(result.stdout))
        self.assertEqual(row['pid'], result.pid)
        self.assertNotIn(b'synthetic-secret-marker', self.path.read_bytes())
        self.assertEqual(reopened.get(self.job)['state'], 'RECOVERY_REQUIRED')
        self.assertEqual(reopened.get(self.job)['state_version'], 3)
        self.assertEqual(len(reopened.unresolved()), 1)

    def test_start_failure_is_persisted_without_pid_or_exit_code(self):
        result = run_command([self.cwd + '/missing'], self.cwd, {}, 3)
        self.record(result)
        row = self.store.get_result(self.attempt)
        self.assertEqual(row['outcome'], 'START_FAILED')
        self.assertIsNone(row['returncode'])
        self.assertIsNone(row['pid'])

    def test_nonzero_exit_is_persisted_as_an_observed_exit(self):
        self.record(self.run_child('raise SystemExit(7)'))
        row = self.store.get_result(self.attempt)
        self.assertEqual((row['outcome'], row['returncode']), ('EXITED', 7))
        self.assertEqual(self.store.get(self.job)['state'], 'RECOVERY_REQUIRED')

    def test_unknown_attempt_does_not_create_evidence(self):
        with self.assertRaises(StoreError):
            self.store.record_result('unknown', 2, 'worker', self.run_child())
        self.assertIsNone(self.store.get_result('unknown'))
        self.assertIsNone(self.store.get_result(self.attempt))

    def test_failed_state_update_rolls_back_observation(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("""CREATE TRIGGER reject_update BEFORE UPDATE ON jobs
                BEGIN SELECT RAISE(ABORT, 'synthetic write failure'); END""")
        with self.assertRaises(sqlite3.IntegrityError):
            self.record(self.run_child())
        self.assertIsNone(self.store.get_result(self.attempt))
        self.assertEqual(self.store.unresolved()[0]['status'], 'INTENT')
        self.assertEqual(self.store.get(self.job)['state_version'], 2)

    def test_duplicate_stale_and_wrong_observer_are_rejected(self):
        result = self.run_child()
        for version, actor in ((1, 'worker'), (2, 'other')):
            with self.assertRaises(StoreError):
                self.record(result, version, actor)
        self.assertIsNone(self.store.get_result(self.attempt))
        self.record(result)
        with self.assertRaises(StoreError):
            self.record(result, 3)
        self.assertEqual(self.store.get(self.job)['state_version'], 3)

    def test_invalid_result_is_not_recorded(self):
        result = self.run_child()
        for invalid in (replace(result, returncode=None),
                        replace(result, outcome='COMPLETED'),
                        replace(result, stdout_discarded=-1)):
            with self.assertRaises(ValueError):
                self.record(invalid)
        self.assertIsNone(self.store.get_result(self.attempt))
        self.assertEqual(self.store.get(self.job)['state_version'], 2)

    def test_late_result_preserves_prior_recovery_reason(self):
        self.store.mark_recovery_required(self.attempt, 'operator', 'manager interrupted')
        self.record(self.run_child(), 3)
        self.assertEqual(self.store.unresolved()[0]['recovery_reason'], 'manager interrupted')
        self.assertEqual(self.store.get(self.job)['state_version'], 4)

    def test_revocation_does_not_prevent_recording_observed_result(self):
        AuthorizationStore(self.path).revoke(self.job, 'owner', 'stop')
        self.record(self.run_child(), 3)
        self.assertEqual(self.store.get(self.job)['state'], 'RECOVERY_REQUIRED')
        self.assertEqual(len(self.store.unresolved()), 1)

    def test_v3_migration_preserves_existing_intent(self):
        # Reconstruct the preceding schema without later tables/columns.
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('DROP TABLE process_observations')
            db.execute('ALTER TABLE approvals DROP COLUMN invocation_digest')
            db.execute('ALTER TABLE attempts DROP COLUMN invocation_digest')
            db.execute('PRAGMA user_version = 3')
        self.store.initialize()
        self.assertEqual(self.store.unresolved()[0]['attempt_id'], self.attempt)
        self.assertIsNone(self.store.get_result(self.attempt))
        self.record(self.run_child())


if __name__ == '__main__':
    unittest.main()
