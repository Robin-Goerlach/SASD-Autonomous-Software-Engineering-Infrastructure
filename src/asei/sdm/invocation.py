"""Provider-neutral binding of a reviewed invocation to a job specification."""

import hashlib
import re
from dataclasses import dataclass

from .store import StoreError


def is_sha256(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


@dataclass(frozen=True)
class InvocationBinding:
    """Digest references supplied by the trusted control plane, not credentials.

    This is not a signature, a verified executable identity or a launch token.
    The eventual launcher must recompute the plan and verify the actual runtime.
    """

    job_id: str
    adapter: str
    specification_digest: str
    invocation_digest: str

    def __post_init__(self):
        if not all(isinstance(value, str) and value.strip()
                   for value in (self.job_id, self.adapter)):
            raise ValueError("Job and adapter identities are required")
        if not all(is_sha256(value) for value in
                   (self.specification_digest, self.invocation_digest)):
            raise ValueError("Expected lowercase SHA-256 digests")


def binding_digest(binding, job_id, adapter, snapshot):
    """Match a supplied binding to the exact persisted specification.

    None remains valid for existing inert storage-only operations. A real
    dispatcher must never treat an unbound approval or intent as launchable.
    """
    if binding is None:
        return None
    if not isinstance(binding, InvocationBinding):
        raise ValueError("Expected an invocation binding")
    spec_digest = hashlib.sha256(snapshot.encode("utf-8")).hexdigest()
    if (binding.job_id != job_id or binding.adapter != adapter
            or binding.specification_digest != spec_digest):
        raise StoreError("Invocation binding differs from the job or adapter")
    return binding.invocation_digest
