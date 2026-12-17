"""Exercise cancellation of real, trusted local children."""

import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from asei.sdm.execution import CancellationBeforeStart, run_command


class CancellationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.cwd = directory.name
        self.python = str(Path(sys.executable).resolve())

    def run_child(self, code, event=None, timeout=5):
        return run_command([self.python, '-I', '-S', '-c', code], self.cwd,
                           {}, timeout, cancel_event=event)

    def test_preexisting_request_prevents_popen(self):
        event = threading.Event()
        event.set()
        with patch('asei.sdm.execution.subprocess.Popen') as popen:
            with self.assertRaises(CancellationBeforeStart):
                self.run_child('raise SystemExit(99)', event)
            popen.assert_not_called()

    def test_invalid_event_rejected_before_launch(self):
        with patch('asei.sdm.execution.subprocess.Popen') as popen:
            with self.assertRaises(ValueError):
                self.run_child('raise SystemExit(99)', object())
            popen.assert_not_called()

    def request_after_ready(self, code):
        event = threading.Event()
        marker = Path(self.cwd) / 'ready'

        def request():
            # Use explicit readiness rather than assuming a signal handler
            # will be installed after some arbitrary startup delay.
            deadline = time.monotonic() + 4
            while not marker.exists() and time.monotonic() < deadline:
                time.sleep(0.01)
            event.set()

        thread = threading.Thread(target=request)
        thread.start()
        try:
            result = self.run_child(code, event)
        finally:
            thread.join(timeout=5)
        self.assertTrue(marker.exists())
        self.assertFalse(thread.is_alive())
        self.assertEqual(result.stop_reason, 'CANCEL_REQUESTED')
        return result

    def test_cancellation_observes_graceful_exit(self):
        result = self.request_after_ready(
            "import signal,time,pathlib,sys; signal.signal(signal.SIGTERM, "
            "lambda *_: sys.exit(0)); pathlib.Path('ready').touch(); time.sleep(20)")
        self.assertEqual((result.outcome, result.returncode), ('EXITED', 0))

    def test_cancellation_escalates_when_term_is_ignored(self):
        result = self.request_after_ready(
            "import signal,time,pathlib; signal.signal(signal.SIGTERM, "
            "signal.SIG_IGN); pathlib.Path('ready').touch(); time.sleep(20)")
        self.assertEqual((result.outcome, result.returncode), ('EXITED', -9))

    def test_timeout_reason_is_distinct(self):
        result = self.run_child('import time; time.sleep(10)', threading.Event(), 0.1)
        self.assertEqual((result.outcome, result.stop_reason), ('TIMED_OUT', 'TIMEOUT'))

    def test_normal_exit_has_no_stop_reason(self):
        result = self.run_child('raise SystemExit(7)', threading.Event())
        self.assertEqual((result.outcome, result.returncode, result.stop_reason),
                         ('EXITED', 7, None))


if __name__ == '__main__':
    unittest.main()
