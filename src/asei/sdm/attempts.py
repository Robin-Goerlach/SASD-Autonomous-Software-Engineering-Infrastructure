"""Durable execution intent, separate from process launch and authorization."""

import uuid
from datetime import datetime, timezone

from .authorization import require_approval
from .store import JobStore, StoreError


def utc_now():
    return datetime.now(timezone.utc).isoformat()


class AttemptStore(JobStore):
    """Record intent for an already authorized job, never launch a process.

    This is an internal manager interface. READY must be established
    by a trusted operator through the separate authorization store.
    An outstanding intent is a global dispatch barrier in the initial
    single-worker operating model.
    """

    def record_intent(self, job_id, expected_version, adapter, actor, *, invocation=None):
        """Reserve one attempt atomically, before any external side effect."""
        if not isinstance(adapter, str) or not adapter.strip():
            raise ValueError("An adapter identity is required")
        if not isinstance(actor, str) or not actor.strip():
            raise ValueError("An actor identity is required")
        attempt_id = str(uuid.uuid4())
        with self._connection("rw") as db:
            self._check_version(db)
            # SQLite serializes competing writers. The unique index is a second
            # line of defense if another caller misses the explicit check.
            db.execute("BEGIN IMMEDIATE")
            try:
                if db.execute("SELECT 1 FROM attempts LIMIT 1").fetchone():
                    raise StoreError("An unresolved attempt blocks dispatch")
                job = db.execute(
                    "SELECT state, state_version, spec_revision, specification FROM jobs WHERE job_id = ?",
                    (job_id,),
                ).fetchone()
                if job is None or job["state"] != "READY":
                    raise StoreError("Job is not READY")
                if job["state_version"] != expected_version:
                    raise StoreError("Stale job version")
                digest = require_approval(db, job_id, job["specification"], adapter, actor, invocation)
                db.execute(
                    """INSERT INTO attempts
                    (attempt_id, job_id, spec_revision, adapter, actor, created_at, status, invocation_digest)
                    VALUES (?, ?, ?, ?, ?, ?, 'INTENT', ?)""",
                    (attempt_id, job_id, job["spec_revision"], adapter, actor, utc_now(), digest),
                )
                # READY is retained until actual launch is observed. Increment
                # the version so stale manager observations cannot be reused.
                db.execute(
                    "UPDATE jobs SET state_version = state_version + 1 WHERE job_id = ?",
                    (job_id,),
                )
                db.commit()
            except BaseException:
                db.rollback()
                raise
        return attempt_id

    def unresolved(self):
        """Return durable observations; never infer that a worker is alive."""
        with self._connection("ro") as db:
            self._check_version(db)
            return [dict(row) for row in db.execute("SELECT * FROM attempts")]

    def mark_recovery_required(self, attempt_id, actor, reason):
        """Record uncertainty after interruption; do not clear the barrier.

        The caller must establish exclusive manager ownership before invoking
        this operation. It does not kill, locate or reconcile OS processes.
        """
        if not all(isinstance(value, str) and value.strip() for value in (actor, reason)):
            raise ValueError("Recovery actor and reason are required")
        with self._connection("rw") as db:
            self._check_version(db)
            db.execute("BEGIN IMMEDIATE")
            try:
                attempt = db.execute(
                    "SELECT job_id, status FROM attempts WHERE attempt_id = ?", (attempt_id,)
                ).fetchone()
                if attempt is None:
                    raise StoreError("Unknown attempt")
                if attempt["status"] == "INTENT":
                    db.execute(
                        """UPDATE attempts SET status = 'RECOVERY_REQUIRED',
                        recovery_actor = ?, recovery_reason = ?, recovery_at = ?
                        WHERE attempt_id = ?""",
                        (actor, reason, utc_now(), attempt_id),
                    )
                    db.execute(
                        """UPDATE jobs SET state = 'RECOVERY_REQUIRED',
                        state_version = state_version + 1 WHERE job_id = ?""",
                        (attempt["job_id"],),
                    )
                # Repeated calls preserve the original recovery evidence.
                db.commit()
            except BaseException:
                db.rollback()
                raise
