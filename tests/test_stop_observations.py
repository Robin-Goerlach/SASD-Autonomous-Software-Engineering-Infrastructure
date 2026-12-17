"""Persist stop reasons without asserting that the job is cancelled."""

import sqlite3
import tempfile
import threading
import unittest
import sys
from contextlib import closing
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

from asei.sdm.authorization import AuthorizationStore
from asei.sdm.execution import run_command
from asei.sdm.observations import ObservationStore


class StopObservationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.cwd = directory.name
        self.path = Path(self.cwd) / 'state.sqlite'
        self.store = ObservationStore(self.path)
        self.store.initialize()
        self.job = self.store.register(dict(project_id='test', objective='test',
            base_commit='a' * 40, allowed_scope='test', criteria_ref='test',
            policy_ref='test', approval_ref='ref'))
        AuthorizationStore(self.path).approve(
            self.job, 0, 'ref', 'test', 'worker', 'owner',
            datetime.now(timezone.utc) + timedelta(hours=1))
        self.attempt = self.store.record_intent(self.job, 1, 'test', 'worker')

    def run_child(self, code, timeout=3, event=None):
        return run_command([str(Path(sys.executable).resolve()), '-I', '-S', '-c', code],
                           self.cwd, {}, timeout, cancel_event=event)

    def record(self, result):
        self.store.record_result(self.attempt, 2, 'worker', result)

    def test_timeout_reason_survives_reopen(self):
        self.record(self.run_child('import time; time.sleep(10)', 0.1))
        reopened = ObservationStore(self.path)
        row = reopened.get_result(self.attempt)
        self.assertEqual((row['outcome'], row['stop_reason']), ('TIMED_OUT', 'TIMEOUT'))
        self.assertEqual(reopened.get(self.job)['state'], 'RECOVERY_REQUIRED')
        self.assertEqual(len(reopened.unresolved()), 1)

    def test_cancel_request_is_not_terminal_job_cancellation(self):
        event = threading.Event()
        marker = Path(self.cwd) / 'ready'

        def request():
            import time
            deadline = time.monotonic() + 2
            while not marker.exists() and time.monotonic() < deadline:
                time.sleep(0.01)
            event.set()

        thread = threading.Thread(target=request)
        thread.start()
        try:
            result = self.run_child("import pathlib,time; pathlib.Path('ready').touch(); time.sleep(10)", 3, event)
        finally:
            thread.join(timeout=3)
        self.assertTrue(marker.exists())
        self.assertEqual(result.stop_reason, 'CANCEL_REQUESTED')
        self.record(result)
        row = self.store.get_result(self.attempt)
        self.assertEqual((row['outcome'], row['stop_reason']), ('EXITED', 'CANCEL_REQUESTED'))
        self.assertEqual(self.store.get(self.job)['state'], 'RECOVERY_REQUIRED')

    def test_inconsistent_reason_rejected_without_state_change(self):
        result = self.run_child('pass')
        for invalid in (replace(result, stop_reason='TIMEOUT'),
                        replace(result, stop_reason='arbitrary text'),
                        replace(result, outcome='TIMED_OUT')):
            with self.assertRaises(ValueError):
                self.record(invalid)
        self.assertIsNone(self.store.get_result(self.attempt))
        self.assertEqual(self.store.get(self.job)['state_version'], 2)

    def test_v4_migration_preserves_existing_observation(self):
        self.record(self.run_child('pass'))
        with closing(sqlite3.connect(self.path)) as db, db:
            # Remove newer columns before reconstructing the v4 table.
            for column in ('stdin_requested', 'stdin_written', 'stdin_status', 'stop_reason'):
                db.execute('ALTER TABLE process_observations DROP COLUMN ' + column)
            db.execute('ALTER TABLE approvals DROP COLUMN invocation_digest')
            db.execute('ALTER TABLE attempts DROP COLUMN invocation_digest')
            db.execute('PRAGMA user_version = 4')
        self.store.initialize()
        row = self.store.get_result(self.attempt)
        self.assertEqual(row['returncode'], 0)
        self.assertIsNone(row['stop_reason'])
        self.assertEqual(self.store.get(self.job)['state'], 'RECOVERY_REQUIRED')
        self.assertEqual(len(self.store.unresolved()), 1)


if __name__ == '__main__':
    unittest.main()
