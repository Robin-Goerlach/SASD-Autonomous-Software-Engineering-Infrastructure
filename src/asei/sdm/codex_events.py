"""Summarize bounded Codex CLI JSONL observations without granting authority."""

import json
from dataclasses import dataclass


MAX_CAPTURE_BYTES = 1024 * 1024
MAX_EVENTS = 10000
ITEM_EVENTS = frozenset(("item.started", "item.updated", "item.completed"))


@dataclass(frozen=True)
class CodexEventSummary:
    reported_status: str
    capture_complete: bool
    sequence_valid: bool
    events_seen: int
    malformed_lines: int
    unknown_events: int
    errors_reported: int
    completed_turns: int
    failed_turns: int


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


def _reject_constant(_value):
    raise ValueError("Nonstandard JSON constant")


def summarize_jsonl(data, *, discarded_bytes=0, output_complete=True):
    """Interpret one fresh, noninteractive turn's retained stdout prefix.

    This is an offline protocol observation, not process or job acceptance.
    No message text, commands, session IDs, reasoning or error payloads are
    returned. Unknown events, incomplete capture or inconsistent ordering
    prevent a positive terminal observation. No quota inference is attempted.
    """
    if not isinstance(data, bytes) or len(data) > MAX_CAPTURE_BYTES:
        raise ValueError("Expected a bounded bytes capture")
    if type(discarded_bytes) is not int or discarded_bytes < 0:
        raise ValueError("Invalid discarded byte count")
    if type(output_complete) is not bool:
        raise ValueError("Invalid output completeness flag")

    # A prefix may end in the middle of a UTF-8 character or JSON record.
    # Inspect only newline-terminated records and never declare it complete.
    complete = output_complete and discarded_bytes == 0 and data.endswith(b"\n")
    lines = data.split(b"\n")[:-1]
    if len(lines) > MAX_EVENTS:
        raise ValueError("Event count exceeds analysis limit")
    phase = "EXPECT_THREAD"
    sequence_valid = True
    seen = malformed = unknown = errors = completed = failed = 0

    for line in lines:
        try:
            event = json.loads(line.decode("utf-8"), object_pairs_hook=_unique_object,
                               parse_constant=_reject_constant)
            if not isinstance(event, dict) or not isinstance(event.get("type"), str):
                raise ValueError("Expected event object with string type")
        except (ValueError, RecursionError):
            malformed += 1
            continue
        seen += 1
        kind = event["type"]
        if kind == "thread.started":
            if phase != "EXPECT_THREAD" or not isinstance(event.get("thread_id"), str) or not event["thread_id"]:
                sequence_valid = False
            else:
                phase = "EXPECT_TURN"
        elif kind == "turn.started":
            if phase != "EXPECT_TURN":
                sequence_valid = False
            else:
                phase = "IN_TURN"
        elif kind in ITEM_EVENTS:
            if phase != "IN_TURN" or not isinstance(event.get("item"), dict):
                sequence_valid = False
        elif kind in ("turn.completed", "turn.failed"):
            if kind == "turn.completed":
                completed += 1
            else:
                failed += 1
            if phase != "IN_TURN":
                sequence_valid = False
            phase = "TERMINAL"
        elif kind == "error":
            errors += 1
        else:
            # Do not export arbitrary provider-controlled strings in reports.
            unknown += 1

    if phase != "TERMINAL":
        sequence_valid = False
    status = "INCONCLUSIVE"
    if errors:
        status = "ERROR_REPORTED"
    elif complete and sequence_valid and not malformed and not unknown:
        if completed == 1 and failed == 0:
            status = "TURN_COMPLETED_REPORTED"
        elif failed == 1 and completed == 0:
            status = "TURN_FAILED_REPORTED"
    return CodexEventSummary(status, complete, sequence_valid, seen, malformed,
                             unknown, errors, completed, failed)
