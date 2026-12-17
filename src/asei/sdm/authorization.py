"""Record explicit, scoped operator decisions in the trusted control plane."""

import hashlib
import json
from datetime import datetime, timezone

from .invocation import binding_digest
from .store import JobStore, StoreError


def _digest(snapshot):
    # Bind approval to the exact persisted specification, including policy,
    # criteria, project and scope. A changed snapshot invalidates approval.
    return hashlib.sha256(snapshot.encode("utf-8")).hexdigest()


def _utc_now():
    return datetime.now(timezone.utc)


def require_approval(db, job_id, snapshot, adapter, actor, invocation=None):
    """Check eligibility inside the same transaction as attempt reservation."""
    approval = db.execute(
        "SELECT * FROM approvals WHERE job_id = ?", (job_id,)
    ).fetchone()
    if approval is None or approval["revoked_at"] is not None:
        raise StoreError("No active approval")
    if approval["spec_digest"] != _digest(snapshot):
        raise StoreError("Specification differs from approved snapshot")
    if approval["adapter"] != adapter or approval["executor_actor"] != actor:
        raise StoreError("Adapter or executor is outside approved scope")
    if datetime.fromisoformat(approval["expires_at"]) <= _utc_now():
        raise StoreError("Approval expired")
    digest = binding_digest(invocation, job_id, adapter, snapshot)
    if approval["invocation_digest"] != digest:
        raise StoreError("Invocation differs from approved plan")
    return digest


class AuthorizationStore(JobStore):
    """Internal API for a trusted operator, not an authentication mechanism.

    Callers must already have verified the human identity, authority, scope,
    dependencies and policy. Agent-controlled input must never invoke this
    API directly. Recording approval does not start or authorize a process
    outside the approved execution boundary.
    """

    def approve(self, job_id, expected_version, approval_ref, adapter,
                executor_actor, approver, expires_at, *, invocation=None):
        """Persist a single approval and advance CREATED to READY atomically."""
        fields = (approval_ref, adapter, executor_actor, approver)
        if not all(isinstance(value, str) and value.strip() for value in fields):
            raise ValueError("Approval reference and identities are required")
        if not isinstance(expires_at, datetime) or expires_at.utcoffset() is None:
            raise ValueError("Expiry must be a timezone-aware datetime")
        expires_at = expires_at.astimezone(timezone.utc)
        with self._connection("rw") as db:
            self._check_version(db)
            db.execute("BEGIN IMMEDIATE")
            try:
                now = _utc_now()
                if expires_at <= now:
                    raise StoreError("Approval must expire in the future")
                job = db.execute("SELECT * FROM jobs WHERE job_id = ?", (job_id,)).fetchone()
                if job is None or job["state"] != "CREATED":
                    raise StoreError("Only CREATED jobs may be approved")
                if job["state_version"] != expected_version:
                    raise StoreError("Stale job version")
                spec = json.loads(job["specification"])
                if spec.get("approval_ref") != approval_ref:
                    raise StoreError("Approval reference differs from specification")
                digest = binding_digest(invocation, job_id, adapter, job["specification"])
                db.execute(
                    """INSERT INTO approvals (job_id, spec_digest, approval_ref, adapter,
                    executor_actor, approver, approved_at, expires_at, invocation_digest)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (job_id, _digest(job["specification"]), approval_ref, adapter,
                     executor_actor, approver, now.isoformat(), expires_at.isoformat(), digest),
                )
                db.execute("UPDATE jobs SET state = 'READY', state_version = state_version + 1 WHERE job_id = ?", (job_id,))
                db.commit()
            except BaseException:
                db.rollback()
                raise

    def revoke(self, job_id, actor, reason):
        """Invalidate approval without claiming that a worker has stopped.

        READY alone is never sufficient for dispatch. A revoked approval
        cannot be reused, and an unresolved attempt remains a barrier.
        Reapproval and active worker cancellation are separate future work.
        """
        if not all(isinstance(value, str) and value.strip() for value in (actor, reason)):
            raise ValueError("Revocation actor and reason are required")
        with self._connection("rw") as db:
            self._check_version(db)
            db.execute("BEGIN IMMEDIATE")
            try:
                result = db.execute(
                    """UPDATE approvals SET revoked_at = ?, revoked_by = ?, revocation_reason = ?
                    WHERE job_id = ? AND revoked_at IS NULL""",
                    (_utc_now().isoformat(), actor, reason, job_id),
                )
                if result.rowcount != 1:
                    raise StoreError("No active approval to revoke")
                db.execute("UPDATE jobs SET state_version = state_version + 1 WHERE job_id = ?", (job_id,))
                db.commit()
            except BaseException:
                db.rollback()
                raise
