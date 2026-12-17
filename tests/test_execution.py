"""Exercise real, harmless processes without provider credentials."""

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from asei.sdm.execution import run_command


class ExecutionTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.cwd = directory.name
        self.python = str(Path(sys.executable).resolve())

    def run_python(self, code, **changes):
        arguments = dict(argv=[self.python, '-I', '-S', '-c', code], cwd=self.cwd,
                         environment={}, timeout=3)
        arguments.update(changes)
        return run_command(**arguments)

    def test_exit_and_separate_streams(self):
        result = self.run_python("import sys; print('out'); print('err', file=sys.stderr)")
        self.assertEqual((result.outcome, result.returncode), ('EXITED', 0))
        self.assertEqual(result.stdout, b'out\n')
        self.assertEqual(result.stderr, b'err\n')
        self.assertTrue(result.output_complete)
        self.assertGreater(result.pid, 0)
        self.assertIsNotNone(result.started_at)

    def test_nonzero_exit_is_not_start_failure(self):
        result = self.run_python('raise SystemExit(7)')
        self.assertEqual((result.outcome, result.returncode), ('EXITED', 7))

    def test_start_failure(self):
        result = self.run_python('', argv=[self.cwd + '/missing'])
        self.assertEqual(result.outcome, 'START_FAILED')
        self.assertIsNone(result.pid)
        self.assertIsNone(result.returncode)
        self.assertEqual(result.start_error, 'FileNotFoundError')

    def test_explicit_environment_and_directory(self):
        with patch.dict(os.environ, {'ASEI_TEST_SECRET': 'synthetic'}):
            result = self.run_python("import os; print(os.getcwd()); print(os.getenv('ASEI_TEST_SECRET')); print(os.getenv('ALLOWED'))",
                                     environment={'ALLOWED': 'yes'})
        self.assertEqual(result.stdout.decode().splitlines(), [self.cwd, 'None', 'yes'])

    def test_output_is_bounded_but_both_streams_are_drained(self):
        result = self.run_python("import sys; sys.stdout.buffer.write(b'x'*200000); sys.stderr.buffer.write(b'y'*150000)",
                                 output_limit=100)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b'x' * 100)
        self.assertEqual(result.stderr, b'y' * 100)
        self.assertEqual((result.stdout_discarded, result.stderr_discarded), (199900, 149900))
        self.assertTrue(result.output_complete)

    def test_timeout_observes_direct_child_exit(self):
        result = self.run_python('import time; time.sleep(10)', timeout=0.1)
        self.assertEqual(result.outcome, 'TIMED_OUT')
        self.assertIsNotNone(result.returncode)

    def test_timeout_escalates_when_child_ignores_term(self):
        result = self.run_python("import signal,time; signal.signal(signal.SIGTERM, signal.SIG_IGN); print('ready', flush=True); time.sleep(10)", timeout=2)
        self.assertEqual(result.stdout, b'ready\n')
        self.assertEqual((result.outcome, result.returncode), ('TIMED_OUT', -9))

    def test_invalid_requests_are_refused(self):
        for changes in ({'argv': ['python']}, {'cwd': '.'}, {'timeout': float('nan')},
                        {'output_limit': -1}, {'environment': {'BAD=KEY': 'x'}}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.run_python('', **changes)

    def test_root_is_refused_before_launch(self):
        with patch('asei.sdm.execution.os.geteuid', return_value=0):
            with self.assertRaises(PermissionError):
                self.run_python('')


if __name__ == '__main__':
    unittest.main()
