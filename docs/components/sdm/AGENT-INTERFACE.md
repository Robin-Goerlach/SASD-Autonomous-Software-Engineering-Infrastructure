# Agent adapter contract

[Deutsch](AGENT-INTERFACE.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Candidate operations
| Operation | Contract |
| --- | --- |
| discover_capabilities | Report supported execution, cancellation, usage, checkpoint and resume features; version and unknown states |
| validate_job | Confirm compatibility, not authority |
| submit_job | Receive job/attempt ID, scoped workspace and approved parameters; return execution handle |
| get_status | Structured observations with timestamp, not self-certified acceptance |
| get_usage | Values, units, source, freshness, known/unknown and limits |
| request_checkpoint | Return available export/artifact metadata or explicit unsupported |
| cancel_job | Request termination; distinguish requested from observed stopped |
| collect_artifacts / collect_diagnostics | Return identified outputs and sanitized failure details |

No method implies every provider supports it. Adapter exceptions map to stable failure classes, retain original diagnostics safely and avoid parsing arbitrary prose as authority. A real integration must use supported structured interfaces and respect provider terms. Codex CLI/SDK/app-server are investigation targets, not committed dependencies.

## Mock
Deterministic configurable outcomes: normal artifact, failed check, crash, hang, quota exhaustion, delayed availability, malformed status and cancellation. The mock consumes no model usage and enables fault injection in isolated tests. Portable handover uses job spec and checkpoint, not private reasoning or a presumed transferable session. Recheck data classification and authority for another provider.

