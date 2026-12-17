"""Persist direct-child observations without granting execution or acceptance."""

from datetime import datetime

from .attempts import AttemptStore, utc_now
from .execution import MAX_INPUT_BYTES, MAX_OUTPUT_BYTES, ProcessResult
from .store import StoreError


def _check_timestamp(value):
    if not isinstance(value, str):
        raise ValueError("An offset-aware timestamp is required")
    if datetime.fromisoformat(value).utcoffset() is None:
        raise ValueError("An offset-aware timestamp is required")


def _validate_input_transport(result):
    """Check transport evidence, not whether the recipient understood input."""
    requested = result.stdin_requested
    written = result.stdin_written
    status = result.stdin_status
    if type(written) is not int or written < 0:
        raise ValueError("Invalid written input count")
    if requested is None:
        if written != 0 or status != "NOT_REQUESTED":
            raise ValueError("Unexpected input transport evidence")
        return
    if type(requested) is not int or not 0 <= written <= requested <= MAX_INPUT_BYTES:
        raise ValueError("Invalid requested input count")
    if result.outcome == "START_FAILED":
        if written != 0 or status != "NOT_STARTED":
            raise ValueError("Input cannot be delivered before launch")
    elif status == "ALL_BYTES_WRITTEN":
        if written != requested:
            raise ValueError("Incomplete input cannot be reported as complete")
    elif status in ("CLOSED_EARLY", "CHILD_EXITED", "STOP_REQUESTED"):
        if written >= requested:
            raise ValueError("Incomplete transport requires unwritten bytes")
        if status == "CHILD_EXITED" and result.returncode is None:
            raise ValueError("Child exit was not observed")
        if status == "STOP_REQUESTED" and result.stop_reason is None:
            raise ValueError("Transport stop requires a stop reason")
    else:
        raise ValueError("Invalid final input transport status")


def _validate_result(result):
    """Reject contradictory observations before touching persistent state."""
    if not isinstance(result, ProcessResult):
        raise TypeError("A ProcessResult is required")
    _check_timestamp(result.ended_at)
    _validate_input_transport(result)
    if result.stop_reason not in (None, "TIMEOUT", "CANCEL_REQUESTED"):
        raise ValueError("Unknown stop reason")
    if result.outcome == "TIMED_OUT" and result.stop_reason != "TIMEOUT":
        raise ValueError("Timeout outcome requires a timeout reason")
    if result.outcome == "EXITED" and result.stop_reason == "TIMEOUT":
        raise ValueError("Timeout reason contradicts ordinary exit")
    if result.outcome == "START_FAILED" and result.stop_reason is not None:
        raise ValueError("No running process to stop")
    if type(result.output_complete) is not bool:
        raise ValueError("Invalid output completeness flag")
    for stream in (result.stdout, result.stderr):
        if not isinstance(stream, bytes) or len(stream) > MAX_OUTPUT_BYTES:
            raise ValueError("Invalid retained output")
    for count in (result.stdout_discarded, result.stderr_discarded):
        if type(count) is not int or not 0 <= count <= 2**63 - 1:
            raise ValueError("Invalid discarded byte count")
    if result.outcome == "START_FAILED":
        if (result.pid is not None or result.returncode is not None
                or result.started_at is not None or result.output_complete
                or result.stdout or result.stderr
                or result.stdout_discarded or result.stderr_discarded):
            raise ValueError("Start failure contradicts observed process data")
        return
    if result.outcome not in ("EXITED", "TIMED_OUT", "RECOVERY_REQUIRED"):
        raise ValueError("Unknown process outcome")
    if type(result.pid) is not int or result.pid <= 0:
        raise ValueError("Invalid direct-child PID")
    _check_timestamp(result.started_at)
    if result.outcome == "RECOVERY_REQUIRED":
        if result.returncode is not None or result.output_complete:
            raise ValueError("Unobserved exit contradicts result")
    elif type(result.returncode) is not int:
        raise ValueError("Observed exit requires a return code")


class ObservationStore(AttemptStore):
    """Internal evidence API; only the trusted manager may call it.

    The current executor observes a direct child, not a contained process
    tree. Consequently even an EXITED result with code zero cannot clear
    the dispatch barrier or authorize independent verification yet.
    """

    def record_result(self, attempt_id, expected_version, observer, result):
        """Record one immutable observation and preserve the recovery barrier."""
        if not isinstance(observer, str) or not observer.strip():
            raise ValueError("Observer identity is required")
        _validate_result(result)
        with self._connection("rw") as db:
            db.execute("BEGIN IMMEDIATE")
            try:
                self._check_version(db)
                attempt = db.execute("""
                    SELECT attempts.*, jobs.state, jobs.state_version
                    FROM attempts JOIN jobs USING (job_id)
                    WHERE attempt_id = ?
                """, (attempt_id,)).fetchone()
                if attempt is None:
                    raise StoreError("Unknown attempt")
                if attempt["actor"] != observer:
                    raise StoreError("Observer differs from recorded executor")
                if attempt["state_version"] != expected_version:
                    raise StoreError("Stale job version")
                if (attempt["status"], attempt["state"]) not in (
                    ("INTENT", "READY"), ("RECOVERY_REQUIRED", "RECOVERY_REQUIRED")
                ):
                    raise StoreError("Inconsistent attempt and job state")
                if db.execute("SELECT 1 FROM process_observations WHERE attempt_id = ?",
                              (attempt_id,)).fetchone():
                    raise StoreError("An observation already exists")

                recorded_at = utc_now()
                # Persist only metadata. Raw stdout/stderr and start-error
                # strings can contain credentials or private project data.
                db.execute("""
                    INSERT INTO process_observations (
                        attempt_id, observer, recorded_at, outcome, pid, returncode,
                        started_at, ended_at, stdout_retained, stderr_retained,
                        stdout_discarded, stderr_discarded, output_complete, stop_reason,
                        stdin_requested, stdin_written, stdin_status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (attempt_id, observer, recorded_at, result.outcome,
                      result.pid, result.returncode, result.started_at, result.ended_at,
                      len(result.stdout), len(result.stderr), result.stdout_discarded,
                      result.stderr_discarded, int(result.output_complete), result.stop_reason,
                      result.stdin_requested, result.stdin_written, result.stdin_status))
                if attempt["status"] == "INTENT":
                    db.execute("""
                        UPDATE attempts SET status = 'RECOVERY_REQUIRED',
                        recovery_actor = ?, recovery_reason = ?, recovery_at = ?
                        WHERE attempt_id = ?
                    """, (observer, "Process settlement not independently established",
                          recorded_at, attempt_id))
                # Retain earlier recovery evidence, including when a late
                # observation arrives after an interruption or revocation.
                db.execute("""
                    UPDATE jobs SET state = 'RECOVERY_REQUIRED',
                    state_version = state_version + 1 WHERE job_id = ?
                """, (attempt["job_id"],))
                db.commit()
            except BaseException:
                db.rollback()
                raise

    def get_result(self, attempt_id):
        """Read retained metadata, or None when no observation exists."""
        with self._connection("ro") as db:
            self._check_version(db)
            row = db.execute("SELECT * FROM process_observations WHERE attempt_id = ?",
                             (attempt_id,)).fetchone()
            return None if row is None else dict(row)
