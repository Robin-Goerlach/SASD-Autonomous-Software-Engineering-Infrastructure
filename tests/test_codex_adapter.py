"""Exercise offline plans and durable binding; never start an agent."""

import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

from asei.sdm.attempts import AttemptStore
from asei.sdm.authorization import AuthorizationStore
from asei.sdm.codex_adapter import assess_result, prepare_invocation
from asei.sdm.execution import MAX_INPUT_BYTES, ProcessResult
from asei.sdm.invocation import InvocationBinding
from asei.sdm.store import StoreError
from test_store import specification


class CodexAdapterTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'state.sqlite'
        self.store = AttemptStore(self.path)
        self.store.initialize()
        self.job = self.store.register(specification())
        self.expiry = datetime.now(timezone.utc) + timedelta(hours=1)

    def plan(self, **changes):
        parameters = dict(executable='/opt/test/codex', executable_sha256='a'*64,
                          cli_version='synthetic-version', workspace='/test/repo',
                          profile_sha256='b'*64, prompt=b'synthetic-private-prompt')
        parameters.update(changes)
        return prepare_invocation(self.store.get(self.job), **parameters)

    def approve(self, invocation):
        AuthorizationStore(self.path).approve(self.job, 0, 'reference-only', 'codex',
            'worker', 'owner', self.expiry, invocation=invocation)

    def reserve(self, invocation):
        return self.store.record_intent(self.job, 1, 'codex', 'worker', invocation=invocation)

    def test_fixed_argv_and_stable_binding_without_prompt_in_repr(self):
        plan = self.plan()
        self.assertEqual(plan.argv, ('/opt/test/codex', '--ask-for-approval', 'never',
                                     'exec', '--json', '--sandbox', 'read-only', '-'))
        self.assertEqual(plan.binding, self.plan().binding)
        self.assertNotIn(plan.prompt.decode(), repr(plan))
        self.assertNotIn(plan.prompt.decode(), repr(plan.binding))
        self.assertNotIn(plan.prompt.decode(), ' '.join(plan.argv))

    def test_changed_parameters_change_binding(self):
        plan = self.plan()
        for changes in (dict(prompt=b'other'), dict(executable='/opt/other/codex'),
                        dict(executable_sha256='c'*64), dict(cli_version='other'),
                        dict(workspace='/other/repo'), dict(profile_sha256='c'*64),
                        dict(sandbox='workspace-write'), dict(timeout=301), dict(output_limit=99)):
            with self.subTest(changes=changes):
                self.assertNotEqual(self.plan(**changes).binding, plan.binding)

    def test_invalid_parameters_are_refused(self):
        for changes in (dict(executable='codex'), dict(workspace='/a/../b'),
                        dict(workspace='/'), dict(executable_sha256='invalid'),
                        dict(profile_sha256='A'*64), dict(cli_version='bad\nlabel'),
                        dict(sandbox='danger-full-access'), dict(timeout=True),
                        dict(timeout=3601), dict(output_limit=0), dict(prompt=b''),
                        dict(prompt=b'\xff'), dict(prompt=b'a\0b'),
                        dict(prompt=b'x'*(MAX_INPUT_BYTES+1))):
            with self.subTest(keys=tuple(changes)), self.assertRaises(ValueError):
                self.plan(**changes)

    def test_binding_persists_and_no_prompt_is_stored(self):
        plan = self.plan()
        self.approve(plan.binding)
        attempt = self.reserve(plan.binding)
        row = AttemptStore(self.path).unresolved()[0]
        self.assertEqual(row['attempt_id'], attempt)
        self.assertEqual(row['invocation_digest'], plan.binding.invocation_digest)
        self.assertNotIn(plan.prompt, self.path.read_bytes())
        self.assertEqual(self.store.get(self.job)['state'], 'READY')

    def test_missing_or_changed_binding_cannot_reserve_bound_job(self):
        plan = self.plan()
        self.approve(plan.binding)
        for binding in (None, self.plan(prompt=b'other').binding,
                        self.plan(workspace='/elsewhere').binding):
            with self.subTest(binding=binding), self.assertRaises(StoreError):
                self.reserve(binding)
        self.assertEqual(self.store.unresolved(), [])
        self.assertEqual(self.store.get(self.job)['state_version'], 1)
        self.reserve(plan.binding)

    def test_binding_from_other_job_or_snapshot_or_adapter_refused(self):
        binding = self.plan().binding
        for changes in (dict(job_id='other'), dict(specification_digest='c'*64),
                        dict(adapter='other')):
            with self.subTest(changes=changes), self.assertRaises(StoreError):
                self.approve(replace(binding, **changes))
        self.assertEqual(self.store.get(self.job)['state'], 'CREATED')

    def test_unbound_approval_cannot_be_upgraded_by_reservation(self):
        self.approve(None)
        with self.assertRaises(StoreError):
            self.reserve(self.plan().binding)
        self.assertEqual(self.store.unresolved(), [])

    def test_revocation_blocks_bound_reservation(self):
        plan = self.plan()
        self.approve(plan.binding)
        AuthorizationStore(self.path).revoke(self.job, 'owner', 'withdrawn')
        with self.assertRaises(StoreError):
            self.store.record_intent(self.job, 2, 'codex', 'worker', invocation=plan.binding)
        self.assertEqual(self.store.unresolved(), [])

    def test_schema6_migration_preserves_unbound_evidence(self):
        self.approve(None)
        attempt = self.reserve(None)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('ALTER TABLE approvals DROP COLUMN invocation_digest')
            db.execute('ALTER TABLE attempts DROP COLUMN invocation_digest')
            db.execute('PRAGMA user_version = 6')
        self.store.initialize()
        row = self.store.unresolved()[0]
        self.assertEqual(row['attempt_id'], attempt)
        self.assertIsNone(row['invocation_digest'])
        with closing(sqlite3.connect(self.path)) as db:
            self.assertIsNone(db.execute('SELECT invocation_digest FROM approvals').fetchone()[0])

    def result(self, **changes):
        plan = self.plan()
        events = [{'type': 'thread.started', 'thread_id': 'private-id'},
                  {'type': 'turn.started'}, {'type': 'turn.completed'}]
        output = b''.join(json.dumps(event).encode() + b'\n' for event in events)
        result = ProcessResult('EXITED', 123, 0, '2026-01-01T00:00:00+00:00',
                               '2026-01-01T00:00:01+00:00', output, b'', 0, 0, True,
                               stdin_requested=len(plan.prompt), stdin_written=len(plan.prompt),
                               stdin_status='ALL_BYTES_WRITTEN')
        return plan, replace(result, **changes)

    def test_clean_report_is_not_acceptance_and_contains_no_raw_output(self):
        plan, result = self.result()
        report = assess_result(plan, result)
        self.assertEqual(report.status, 'TURN_REPORTED_WITH_CLEAN_EXIT')
        self.assertNotIn('private-id', repr(report))
        self.assertNotEqual(report.status, 'COMPLETED')

    def test_provider_completion_does_not_override_process_failure(self):
        for changes in (dict(returncode=7), dict(outcome='TIMED_OUT', stop_reason='TIMEOUT'),
                        dict(stop_reason='CANCEL_REQUESTED'), dict(outcome='RECOVERY_REQUIRED', returncode=None)):
            with self.subTest(changes=changes):
                plan, result = self.result(**changes)
                report = assess_result(plan, result)
                self.assertEqual(report.status, 'PROCESS_NOT_CLEAN')
                self.assertEqual(report.provider.reported_status, 'TURN_COMPLETED_REPORTED')

    def test_clean_exit_does_not_override_incomplete_input_or_protocol(self):
        for changes, expected in ((dict(stdin_written=0, stdin_status='CLOSED_EARLY'), 'INPUT_INCOMPLETE'),
                                  (dict(stdin_requested=1, stdin_written=1), 'INPUT_INCOMPLETE'),
                                  (dict(stdout_discarded=1), 'PROTOCOL_INCONCLUSIVE'),
                                  (dict(stderr_discarded=1), 'PROTOCOL_INCONCLUSIVE'),
                                  (dict(output_complete=False), 'PROTOCOL_INCONCLUSIVE'),
                                  (dict(stdout=b'not JSON\n'), 'PROTOCOL_INCONCLUSIVE')):
            with self.subTest(changes=changes):
                plan, result = self.result(**changes)
                self.assertEqual(assess_result(plan, result).status, expected)
        plan, result = self.result()
        self.assertEqual(assess_result(replace(plan, output_limit=1), result).status,
                         'PROTOCOL_INCONCLUSIVE')

    def test_start_failure_never_parses_provider_evidence(self):
        plan, result = self.result(outcome='START_FAILED', pid=None, returncode=None)
        report = assess_result(plan, result)
        self.assertEqual(report.status, 'START_FAILED')
        self.assertIsNone(report.provider)

    def test_binding_validates_digest_shape(self):
        with self.assertRaises(ValueError):
            InvocationBinding(self.job, 'codex', 'a'*64, 'bad')


if __name__ == '__main__':
    unittest.main()
