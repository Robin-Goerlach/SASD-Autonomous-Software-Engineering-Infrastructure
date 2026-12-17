"""Persist bounded input evidence without storing the input or trusting receipt."""

import json
import sqlite3
import sys
import tempfile
import unittest
from contextlib import closing
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

from asei.sdm.authorization import AuthorizationStore
from asei.sdm.execution import MAX_INPUT_BYTES, run_command
from asei.sdm.observations import ObservationStore
from asei.sdm.reporting import ReportStore


class InputObservationTests(unittest.TestCase):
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

    def run_child(self, data=None, code='import sys; sys.stdin.buffer.read()', timeout=3):
        return run_command([str(Path(sys.executable).resolve()), '-I', '-S', '-c', code],
                           self.cwd, {}, timeout, stdin_data=data)

    def record(self, result):
        self.store.record_result(self.attempt, 2, 'worker', result)
        return ObservationStore(self.path).get_result(self.attempt)

    def test_complete_input_is_persistent_and_reported_without_content(self):
        data = b'synthetic-private-prompt-marker'
        row = self.record(self.run_child(data))
        self.assertEqual((row['stdin_requested'], row['stdin_written'], row['stdin_status']),
                         (len(data), len(data), 'ALL_BYTES_WRITTEN'))
        report = ReportStore(self.path).inspect(self.job, True)
        self.assertEqual(report['attempts'][0]['observation']['stdin_written'], len(data))
        self.assertFalse(report['dispatch_enabled'])
        self.assertEqual(report['unresolved_attempts'], 1)
        self.assertEqual(report['job']['state'], 'RECOVERY_REQUIRED')
        self.assertNotIn(data, self.path.read_bytes())
        self.assertNotIn(data.decode(), json.dumps(report))

    def test_timeout_preserves_partial_transport(self):
        row = self.record(self.run_child(b'x' * MAX_INPUT_BYTES,
                                         'import time; time.sleep(20)', 0.2))
        self.assertEqual((row['outcome'], row['stdin_status']), ('TIMED_OUT', 'STOP_REQUESTED'))
        self.assertLess(row['stdin_written'], row['stdin_requested'])

    def test_start_failure_preserves_requested_size(self):
        row = self.record(run_command([self.cwd + '/missing'], self.cwd, {}, 3, stdin_data=b'x'))
        self.assertEqual((row['stdin_requested'], row['stdin_written'], row['stdin_status']),
                         (1, 0, 'NOT_STARTED'))

    def test_no_input_is_explicit_not_requested(self):
        row = self.record(self.run_child())
        self.assertEqual((row['stdin_requested'], row['stdin_written'], row['stdin_status']),
                         (None, 0, 'NOT_REQUESTED'))

    def test_empty_input_is_distinct_from_absent(self):
        row = self.record(self.run_child(b''))
        self.assertEqual((row['stdin_requested'], row['stdin_written'], row['stdin_status']),
                         (0, 0, 'ALL_BYTES_WRITTEN'))

    def test_invalid_transport_never_changes_state(self):
        result = self.run_child(b'abc')
        for changes in (dict(stdin_written=4), dict(stdin_written=-1),
                        dict(stdin_written=True), dict(stdin_requested=MAX_INPUT_BYTES+1),
                        dict(stdin_written=2), dict(stdin_status='PENDING'),
                        dict(stdin_status='NOT_STARTED'), dict(stdin_requested=None),
                        dict(stdin_written=1, stdin_status='STOP_REQUESTED'),
                        dict(stdin_written=3, stdin_status='CLOSED_EARLY')):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.record(replace(result, **changes))
        self.assertIsNone(self.store.get_result(self.attempt))
        self.assertEqual(self.store.get(self.job)['state_version'], 2)

    def test_v5_migration_keeps_unknown_distinct_from_no_input(self):
        before = self.record(self.run_child())
        # Reconstruct the preceding table shape without changing old evidence.
        with closing(sqlite3.connect(self.path)) as db, db:
            for column in ('stdin_requested', 'stdin_written', 'stdin_status'):
                db.execute('ALTER TABLE process_observations DROP COLUMN ' + column)
            db.execute('ALTER TABLE approvals DROP COLUMN invocation_digest')
            db.execute('ALTER TABLE attempts DROP COLUMN invocation_digest')
            db.execute('PRAGMA user_version = 5')
        self.store.initialize()
        after = self.store.get_result(self.attempt)
        for name in ('stdin_requested', 'stdin_written', 'stdin_status'):
            self.assertIsNone(after.pop(name))
            before.pop(name)
        self.assertEqual(after, before)
        self.assertEqual(self.store.get(self.job)['state'], 'RECOVERY_REQUIRED')
        self.assertIsNone(ReportStore(self.path).inspect(self.job, True)['attempts'][0]['observation']['stdin_status'])

    def test_atomic_rollback_preserves_intent(self):
        result = self.run_child(b'abc')
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("""CREATE TRIGGER reject_update BEFORE UPDATE ON jobs
                BEGIN SELECT RAISE(ABORT, 'synthetic write failure'); END""")
        with self.assertRaises(sqlite3.IntegrityError):
            self.record(result)
        self.assertIsNone(self.store.get_result(self.attempt))
        self.assertEqual(self.store.unresolved()[0]['status'], 'INTENT')


if __name__ == '__main__':
    unittest.main()
