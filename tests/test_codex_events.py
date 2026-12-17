"""Test documented event shapes without invoking Codex or a provider."""

import json
import unittest
from dataclasses import asdict

from asei.sdm.codex_events import MAX_CAPTURE_BYTES, MAX_EVENTS, summarize_jsonl


def stream(*events):
    return b"".join(json.dumps(event).encode("utf-8") + b"\n" for event in events)


THREAD = {"type": "thread.started", "thread_id": "private-thread-marker"}
TURN = {"type": "turn.started"}
DONE = {"type": "turn.completed", "usage": {"input_tokens": 9}}
FAIL = {"type": "turn.failed", "error": {"message": "private-error-marker"}}


class CodexEventTests(unittest.TestCase):
    def test_completed_turn_is_only_a_provider_observation(self):
        item = {"type": "item.completed", "item": {"type": "agent_message", "text": "private-message"}}
        result = summarize_jsonl(stream(THREAD, TURN, item, DONE))
        self.assertEqual(result.reported_status, "TURN_COMPLETED_REPORTED")
        self.assertEqual(result.events_seen, 4)
        self.assertTrue(result.capture_complete)
        self.assertTrue(result.sequence_valid)
        self.assertNotIn("private-", json.dumps(asdict(result)))

    def test_failed_turn_is_distinct_from_completed(self):
        result = summarize_jsonl(stream(THREAD, TURN, FAIL))
        self.assertEqual(result.reported_status, "TURN_FAILED_REPORTED")
        self.assertEqual(result.failed_turns, 1)
        self.assertNotIn("private-error", repr(result))

    def test_error_event_is_not_quota_or_success(self):
        result = summarize_jsonl(stream(THREAD, TURN, {"type": "error", "message": "quota reset tomorrow"}, DONE))
        self.assertEqual(result.reported_status, "ERROR_REPORTED")
        self.assertEqual(result.errors_reported, 1)
        self.assertNotIn("quota", repr(result))

    def test_truncated_capture_cannot_report_completed(self):
        data = stream(THREAD, TURN, DONE)
        for arguments in ({"discarded_bytes": 1}, {"output_complete": False}):
            with self.subTest(arguments=arguments):
                result = summarize_jsonl(data, **arguments)
                self.assertEqual(result.reported_status, "INCONCLUSIVE")
                self.assertFalse(result.capture_complete)
        self.assertEqual(summarize_jsonl(data[:-1]).reported_status, "INCONCLUSIVE")

    def test_partial_utf8_suffix_is_not_parsed(self):
        result = summarize_jsonl(stream(THREAD, TURN) + b'\xf0\x9f', discarded_bytes=2)
        self.assertEqual(result.reported_status, "INCONCLUSIVE")
        self.assertEqual(result.malformed_lines, 0)

    def test_malformed_and_ambiguous_json_blocks_positive_observation(self):
        for bad in (b'not-json', b'\xff', b'{"type":"error","type":"turn.completed"}',
                    b'{"type":"item.updated","item":{"value":NaN}}', b'[]', b''):
            with self.subTest(bad=bad):
                result = summarize_jsonl(stream(THREAD, TURN) + bad + b'\n' + stream(DONE))
                self.assertEqual(result.reported_status, "INCONCLUSIVE")
                self.assertEqual(result.malformed_lines, 1)

    def test_unknown_event_blocks_positive_observation_without_exporting_text(self):
        result = summarize_jsonl(stream(THREAD, TURN, {"type": "private-future-event"}, DONE))
        self.assertEqual(result.reported_status, "INCONCLUSIVE")
        self.assertEqual(result.unknown_events, 1)
        self.assertNotIn("private-future-event", repr(result))

    def test_inconsistent_sequences_are_not_accepted(self):
        for events in ((DONE,), (TURN, THREAD, DONE), (THREAD, TURN, DONE, FAIL),
                       (THREAD, TURN, DONE, TURN, DONE), (THREAD, TURN),
                       (THREAD, TURN, {"type": "item.completed"}, DONE),
                       (THREAD, TURN, DONE, {"type": "item.updated", "item": {}})):
            with self.subTest(events=events):
                result = summarize_jsonl(stream(*events))
                self.assertFalse(result.sequence_valid)
                self.assertEqual(result.reported_status, "INCONCLUSIVE")

    def test_input_limits(self):
        for data, arguments in ((b'x' * (MAX_CAPTURE_BYTES + 1), {}),
                                (b'\n' * (MAX_EVENTS + 1), {}),
                                (b'', {"discarded_bytes": -1}),
                                (b'', {"discarded_bytes": True}),
                                (b'', {"output_complete": 1}), ('text', {})):
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                summarize_jsonl(data, **arguments)

    def test_empty_capture_is_inconclusive(self):
        result = summarize_jsonl(b'')
        self.assertEqual(result.reported_status, "INCONCLUSIVE")
        self.assertEqual(result.events_seen, 0)
        self.assertFalse(result.capture_complete)


if __name__ == '__main__':
    unittest.main()
