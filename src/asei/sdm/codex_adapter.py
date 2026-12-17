"""Prepare and interpret Codex invocations offline; never launch a process."""

import hashlib
import json
import posixpath
from dataclasses import dataclass, field

from .codex_events import CodexEventSummary, summarize_jsonl
from .execution import MAX_INPUT_BYTES, MAX_OUTPUT_BYTES, ProcessResult
from .invocation import InvocationBinding, is_sha256
from .store import REQUIRED_FIELDS


def _absolute_path(value):
    # Lexical validation only: the target host must still verify ownership,
    # symlinks, executable content and actual workspace identity at launch.
    return (isinstance(value, str) and value.startswith("/")
            and not value.startswith("//") and value != "/"
            and "\0" not in value and value == posixpath.normpath(value))


@dataclass(frozen=True)
class CodexInvocation:
    """An inert plan, including references to a reviewed runtime profile.

    The binary and profile hashes are expected values, not host observations.
    Prompt bytes are deliberately excluded from the generated repr.
    No environment, credential, trust or launch configuration is applied here.
    """

    job_id: str
    specification_digest: str
    executable: str
    executable_sha256: str
    cli_version: str
    workspace: str
    profile_sha256: str
    sandbox: str
    timeout: int
    output_limit: int
    prompt: bytes = field(repr=False)

    def __post_init__(self):
        if not isinstance(self.job_id, str) or not self.job_id.strip():
            raise ValueError("Job identity is required")
        if not all(is_sha256(value) for value in (self.specification_digest,
                                                  self.executable_sha256, self.profile_sha256)):
            raise ValueError("Expected lowercase SHA-256 digests")
        if not _absolute_path(self.executable) or not _absolute_path(self.workspace):
            raise ValueError("Absolute normalized executable and workspace paths required")
        if (not isinstance(self.cli_version, str) or not self.cli_version.strip()
                or len(self.cli_version) > 128 or not self.cli_version.isprintable()):
            raise ValueError("Expected a bounded CLI version label")
        if self.sandbox not in ("read-only", "workspace-write"):
            raise ValueError("Unsupported sandbox selection")
        if type(self.timeout) is not int or not 1 <= self.timeout <= 3600:
            raise ValueError("Invalid invocation timeout")
        if type(self.output_limit) is not int or not 1 <= self.output_limit <= MAX_OUTPUT_BYTES:
            raise ValueError("Invalid invocation output limit")
        if (not isinstance(self.prompt, bytes) or not 0 < len(self.prompt) <= MAX_INPUT_BYTES
                or b"\0" in self.prompt or not self.prompt.decode("utf-8").strip()):
            raise ValueError("Expected a bounded, nonempty UTF-8 prompt")

    @property
    def argv(self):
        """Fixed documented CLI shape; no arbitrary extra flags or prompt in argv."""
        return (self.executable, "--ask-for-approval", "never", "exec", "--json",
                "--sandbox", self.sandbox, "-")

    @property
    def binding(self):
        # A versioned canonical description binds the exact prompt bytes and
        # explicit parameters. It does not bind mutable external runtime state
        # until the expected profile and executable have been verified there.
        description = {
            "format": 1,
            "adapter": "codex",
            "job_id": self.job_id,
            "specification_digest": self.specification_digest,
            "argv": self.argv,
            "executable_sha256": self.executable_sha256,
            "cli_version": self.cli_version,
            "workspace": self.workspace,
            "profile_sha256": self.profile_sha256,
            "timeout": self.timeout,
            "output_limit": self.output_limit,
            "prompt_sha256": hashlib.sha256(self.prompt).hexdigest(),
        }
        encoded = json.dumps(description, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return InvocationBinding(self.job_id, "codex", self.specification_digest,
                                 hashlib.sha256(encoded).hexdigest())


def prepare_invocation(job, *, executable, executable_sha256, cli_version,
                       workspace, profile_sha256, prompt, sandbox="read-only",
                       timeout=300, output_limit=MAX_OUTPUT_BYTES):
    """Prepare a reviewable plan from a detached stored job and trusted input.

    The operator must review the exact prompt and scope before approval. The
    plan alone proves neither CLI capabilities nor permission to send data.
    """
    spec = job["specification"]
    if (not isinstance(spec, dict) or set(spec) != set(REQUIRED_FIELDS)
            or not all(isinstance(value, str) and value.strip() for value in spec.values())):
        raise ValueError("Expected the seven supported job specification fields")
    # Match the canonical representation used by JobStore.register.
    snapshot = json.dumps(spec, sort_keys=True, allow_nan=False).encode("utf-8")
    return CodexInvocation(job["job_id"], hashlib.sha256(snapshot).hexdigest(), executable,
                           executable_sha256, cli_version, workspace, profile_sha256,
                           sandbox, timeout, output_limit, prompt)


@dataclass(frozen=True)
class CodexAssessment:
    """Combined local/protocol observation, never acceptance or launch evidence."""

    status: str
    provider: CodexEventSummary | None


def assess_result(plan, result):
    """Interpret a supplied result; its provenance must be verified elsewhere."""
    if not isinstance(plan, CodexInvocation) or not isinstance(result, ProcessResult):
        raise TypeError("Expected an invocation and process result")
    if result.outcome == "START_FAILED":
        return CodexAssessment("START_FAILED", None)
    try:
        provider = summarize_jsonl(result.stdout, discarded_bytes=result.stdout_discarded,
                                   output_complete=result.output_complete)
    except ValueError:
        # The bounded parser refuses oversized or invalid captures. Do not
        # transform a refusal into a positive observation or export its data.
        return CodexAssessment("PROTOCOL_INCONCLUSIVE", None)
    if (result.outcome != "EXITED" or type(result.returncode) is not int
            or result.returncode != 0 or result.stop_reason is not None):
        return CodexAssessment("PROCESS_NOT_CLEAN", provider)
    if (result.stdin_status != "ALL_BYTES_WRITTEN"
            or type(result.stdin_requested) is not int or type(result.stdin_written) is not int
            or result.stdin_requested != len(plan.prompt) or result.stdin_written != len(plan.prompt)):
        return CodexAssessment("INPUT_INCOMPLETE", provider)
    if (provider.reported_status != "TURN_COMPLETED_REPORTED"
            or len(result.stdout) > plan.output_limit or len(result.stderr) > plan.output_limit
            or type(result.stderr_discarded) is not int or result.stderr_discarded != 0):
        return CodexAssessment("PROTOCOL_INCONCLUSIVE", provider)
    return CodexAssessment("TURN_REPORTED_WITH_CLEAN_EXIT", provider)
