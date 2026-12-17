"""Read consistent management snapshots without changing job evidence."""

import hashlib
import json
from datetime import datetime, timezone

from .store import JobStore


def _summary(row):
    """Expose identifiers and state, not the complete task or its prompt."""
    return {
        "job_id": row["job_id"],
        "project_id": json.loads(row["specification"])["project_id"],
        "spec_revision": row["spec_revision"],
        "state": row["state"],
        "state_version": row["state_version"],
        "created_at": row["created_at"],
    }


def _approval_status(approval, job, now):
    # This is a description of stored evidence, never an authorization
    # decision. Actual eligibility also requires external policy and isolation.
    if approval is None:
        return "MISSING"
    if approval["revoked_at"] is not None:
        return "REVOKED"
    digest = hashlib.sha256(job["specification"].encode("utf-8")).hexdigest()
    if approval["spec_digest"] != digest:
        return "SPECIFICATION_MISMATCH"
    if datetime.fromisoformat(approval["expires_at"]) <= now:
        return "EXPIRED"
    return "RECORDED"


class ReportStore(JobStore):
    """Local read-only reporting for the trusted manager/operator."""

    @staticmethod
    def _context(db):
        # Every currently representable attempt is unresolved (schema 7).
        # Report this independently of a specific job's stored READY state.
        count = db.execute("SELECT COUNT(*) FROM attempts").fetchone()[0]
        return {"dispatch_enabled": False, "unresolved_attempts": count}

    def overview(self):
        with self._connection("ro") as db:
            # SQLite read transactions pin a snapshot across multiple queries.
            # Without one, a concurrent writer could change the barrier between
            # reading the job rows and the attempt ledger.
            db.execute("BEGIN")
            self._check_version(db)
            result = self._context(db)
            rows = db.execute("SELECT * FROM jobs ORDER BY created_at, job_id")
            result["jobs"] = [_summary(row) for row in rows]
            return result

    def inspect(self, job_id, include_attempts=False):
        with self._connection("ro") as db:
            db.execute("BEGIN")
            self._check_version(db)
            job = db.execute("SELECT * FROM jobs WHERE job_id = ?", (job_id,)).fetchone()
            if job is None:
                return None
            result = self._context(db)
            result["job"] = _summary(job)
            approval = db.execute("SELECT * FROM approvals WHERE job_id = ?",
                                  (job_id,)).fetchone()
            result["approval_status"] = _approval_status(
                approval, job, datetime.now(timezone.utc))
            if include_attempts:
                # Exclude free-text recovery reasons and identities from the
                # initial report. No raw stdout/stderr is persisted at all.
                attempts = db.execute("""
                    SELECT attempt_id, spec_revision, adapter, status, created_at,
                           recovery_at FROM attempts WHERE job_id = ?
                    ORDER BY created_at, attempt_id
                """, (job_id,)).fetchall()
                result["attempts"] = []
                for attempt in attempts:
                    item = dict(attempt)
                    observation = db.execute("""
                        SELECT outcome, pid, returncode, started_at, ended_at,
                               recorded_at, stdout_retained, stderr_retained,
                               stdout_discarded, stderr_discarded, output_complete,
                               stop_reason, stdin_requested, stdin_written, stdin_status
                        FROM process_observations WHERE attempt_id = ?
                    """, (attempt["attempt_id"],)).fetchone()
                    item["observation"] = None if observation is None else dict(observation)
                    result["attempts"].append(item)
            return result
