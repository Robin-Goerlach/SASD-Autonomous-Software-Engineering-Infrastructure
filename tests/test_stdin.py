"""Exercise bounded input transport with real, trusted local programs."""

import hashlib
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from asei.sdm.execution import (CancellationBeforeStart, MAX_INPUT_BYTES,
                                run_command)


class InputTransportTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.cwd = directory.name
        self.python = str(Path(sys.executable).resolve())

    def run_child(self, code, **changes):
        arguments = dict(argv=[self.python, '-I', '-S', '-c', code],
                         cwd=self.cwd, environment={}, timeout=5)
        arguments.update(changes)
        return run_command(**arguments)

    def test_default_and_explicit_empty_input(self):
        for data, requested, status in ((None, None, 'NOT_REQUESTED'),
                                        (b'', 0, 'ALL_BYTES_WRITTEN')):
            with self.subTest(data=data):
                result = self.run_child('import sys; print(len(sys.stdin.buffer.read()))',
                                        stdin_data=data)
                self.assertEqual((result.outcome, result.returncode), ('EXITED', 0))
                self.assertEqual(result.stdout, b'0\n')
                self.assertEqual((result.stdin_requested, result.stdin_written,
                                  result.stdin_status), (requested, 0, status))

    def test_binary_input_and_eof(self):
        data = 'Grüße\n'.encode() + b'\x00\xff'
        result = self.run_child('import sys; print(sys.stdin.buffer.read().hex())',
                                stdin_data=data)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, data.hex().encode() + b'\n')
        self.assertEqual(result.stdin_status, 'ALL_BYTES_WRITTEN')
        self.assertEqual((result.stdin_requested, result.stdin_written), (len(data), len(data)))

    def test_input_and_large_outputs_do_not_deadlock(self):
        # The child fills both output pipes before reading stdin. A blocking
        # write of the entire input would deadlock this otherwise valid job.
        data = bytes(range(256)) * (MAX_INPUT_BYTES // 256)
        code = ("import hashlib,sys; sys.stderr.buffer.write(b'e'*200000); "
                "sys.stderr.flush(); sys.stdout.buffer.write(b'o'*200000); "
                "sys.stdout.flush(); print(hashlib.sha256(sys.stdin.buffer.read()).hexdigest())")
        result = self.run_child(code, stdin_data=data, output_limit=300000)
        digest = hashlib.sha256(data).hexdigest().encode()
        self.assertEqual((result.outcome, result.returncode), ('EXITED', 0))
        self.assertEqual(result.stdout, b'o' * 200000 + digest + b'\n')
        self.assertEqual(result.stderr, b'e' * 200000)
        self.assertEqual(result.stdin_written, MAX_INPUT_BYTES)
        self.assertEqual(result.stdin_status, 'ALL_BYTES_WRITTEN')
        self.assertTrue(result.output_complete)

    def test_input_is_not_added_to_arguments_or_environment(self):
        data = b'synthetic-marker-not-in-command'
        code = ("import os,sys; data=sys.stdin.buffer.read(); "
                "argv=open('/proc/self/cmdline','rb').read(); "
                "env=open('/proc/self/environ','rb').read(); "
                "print(len(data), data in argv, data in env)")
        result = self.run_child(code, stdin_data=data)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, f'{len(data)} False False\n'.encode())
        self.assertNotIn(data.decode(), repr(result))

    def test_child_closes_input_before_reading_all_bytes(self):
        result = self.run_child("import os,time; os.close(0); print('closed', flush=True); time.sleep(0.2)",
                                stdin_data=b'x' * MAX_INPUT_BYTES)
        self.assertEqual((result.outcome, result.returncode), ('EXITED', 0))
        self.assertEqual(result.stdout, b'closed\n')
        self.assertIn(result.stdin_status, ('CLOSED_EARLY', 'CHILD_EXITED'))
        self.assertLess(result.stdin_written, result.stdin_requested)

    def test_timeout_while_receiver_does_not_read(self):
        result = self.run_child("import time; print('ready', flush=True); time.sleep(20)",
                                stdin_data=b'x' * MAX_INPUT_BYTES, timeout=0.8)
        self.assertEqual(result.stdout, b'ready\n')
        self.assertEqual((result.outcome, result.stop_reason), ('TIMED_OUT', 'TIMEOUT'))
        self.assertEqual(result.stdin_status, 'STOP_REQUESTED')
        self.assertLess(result.stdin_written, result.stdin_requested)

    def test_cancel_while_receiver_does_not_read(self):
        event = threading.Event()
        ready = Path(self.cwd) / 'ready'

        def request():
            deadline = time.monotonic() + 4
            while not ready.exists() and time.monotonic() < deadline:
                time.sleep(0.01)
            event.set()

        thread = threading.Thread(target=request)
        thread.start()
        try:
            result = self.run_child("import pathlib,time; pathlib.Path('ready').touch(); time.sleep(20)",
                                    stdin_data=b'x' * MAX_INPUT_BYTES, cancel_event=event)
        finally:
            thread.join(timeout=5)
        self.assertTrue(ready.exists())
        self.assertFalse(thread.is_alive())
        self.assertEqual((result.outcome, result.stop_reason), ('EXITED', 'CANCEL_REQUESTED'))
        self.assertEqual(result.stdin_status, 'STOP_REQUESTED')
        self.assertLess(result.stdin_written, result.stdin_requested)

    def test_start_failure_keeps_input_metadata_only(self):
        data = b'synthetic-private-input'
        result = self.run_child('', argv=[self.cwd + '/missing'], stdin_data=data)
        self.assertEqual(result.outcome, 'START_FAILED')
        self.assertEqual((result.stdin_requested, result.stdin_written, result.stdin_status),
                         (len(data), 0, 'NOT_STARTED'))
        self.assertNotIn(data.decode(), repr(result))

    def test_invalid_input_rejected_before_launch(self):
        with patch('asei.sdm.execution.subprocess.Popen') as popen:
            for data in ('text', bytearray(b'x'), b'x' * (MAX_INPUT_BYTES + 1)):
                with self.subTest(kind=type(data).__name__), self.assertRaises(ValueError):
                    self.run_child('', stdin_data=data)
            popen.assert_not_called()

    def test_preexisting_cancellation_prevents_input_delivery(self):
        event = threading.Event()
        event.set()
        with patch('asei.sdm.execution.subprocess.Popen') as popen:
            with self.assertRaises(CancellationBeforeStart):
                self.run_child('', stdin_data=b'x', cancel_event=event)
            popen.assert_not_called()


if __name__ == '__main__':
    unittest.main()
