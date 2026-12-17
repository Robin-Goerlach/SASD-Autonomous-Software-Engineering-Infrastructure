# Agent adapter contract

[Deutsch](AGENT-INTERFACE.de.md)

> Contract working draft · updated 2026-12-17 · Partial implementation evidence below; no operational acceptance claimed.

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

## Test fixtures (not a product milestone)
Deterministic configurable outcomes: normal artifact, failed check, crash, hang, quota exhaustion, delayed availability, malformed status and cancellation. The mock consumes no model usage and enables fault injection in isolated tests. Portable handover uses job spec and checkpoint, not private reasoning or a presumed transferable session. Recheck data classification and authority for another provider.


## Provider independence and first implementation (2026-12-17)
The core is not a Codex wrapper. SDM owns job identity, authority, scheduling, persisted state, resource policy, checkpoint and evidence. A generic process executor owns OS-level execution, not provider semantics. The adapter maps a provider's supported interface into the contract above; never grants permission. First real adapter is Codex, together with the generic executor. Claude Code is a candidate second real adapter; no code or supported behavior yet. Test doubles are used only for concrete failure paths.

Adapter identity (provider, implementation version, executable/version, supported protocol and model where known), capability snapshot, auth reference (not secret), provider-specific opaque session ref and raw event provenance belong to an attempt. Store normalized events with schema/version, time, attempt, source, type and payload; preserve sanitized original diagnostics for troubleshooting. Normalize process status, provider-reported status, rate/quota/cost and verification independently. Distinguish SUPPORTED, UNSUPPORTED, UNKNOWN and TEMPORARILY_UNAVAILABLE; missing capability cannot satisfy a mandatory job requirement. Do not equate paid API, subscription, request rate and local limits. Unknown reset time remains unknown. Supported session resume can refer only to compatible provider/session/account/workspace. Cancellation requested is not observed termination; reconciling actual process is generic.

Interface clarification: submit_job takes immutable approved job/attempt, effective project identity/environment, explicit workspace and limits, resolved adapter parameters. validate_job checks capability compatibility, not permission. The adapter may translate repository instructions or approved prompt format, never redefine task scope. collect_artifacts returns digests and provenance; independent verifier determines correctness. A new adapter should need no edits to job/state machine, SQLite schema semantics, scheduler, process supervisor, verifier, reports or policy for ordinary provider replacement; extensions to a versioned capability contract need reviewed backward-compatible change or migration. Keep adapter loading explicit/trusted; no arbitrary executable from untrusted repo config.

Illustrative user config (not a committed schema):
```toml
[agent]
provider = "codex"
executable = "/path/to/codex"
```
For a later supported Claude Code installation, provider = "claude-code" and executable = "/path/to/claude"; use supported auth setup separately. Optional project-level selection is future design. Changing provider must not implicitly change scope, network, budget or credentials. Existing jobs retain their recorded adapter; switching a job creates a new attempt after approval, data classification and checkpoint compatibility validation. No portable provider session promise. Transfer approved external context: job spec, repo/base, captured changes including untracked relevant artifacts, outstanding decisions, tests, criteria and limits; never private reasoning/credentials. Handover is not quota evasion.

Verification: ordinary command and Codex through common executor; contract/negative-capability tests using fixtures, then a second real adapter with the same bounded task and protected acceptance checks, measuring core changes and documenting limitations. No claim of provider portability until actual second-adapter evidence. Provider-specific authentication, billing, approval, events and session behaviors must be checked against installed versions and official docs; no claim that Claude and Codex are equivalent. See [Stage 1 requirements](../../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md) and [implementation brief](../../strategy/IMPLEMENTATION-BRIEF.md).

## Partial Codex protocol implementation (2026-12-17)

The offline codex_events module summarizes bounded stdout JSONL for one fresh turn. It recognizes the documented lifecycle/item/error envelopes, refuses to report positive terminal evidence from incomplete or ambiguous captures, and exports only status/counters. Reference: https://learn.chatgpt.com/docs/non-interactive-mode (observed 2026-12-17). It does not execute Codex, validate all payload fields, determine provider quota, persist sessions or grant authority. It is not yet a full adapter or proof of portability. See [developer evidence](FIRST-INCREMENT.md) for scope and tests.

## Provider-neutral stdin transport (2026-12-17)

The generic executor can now feed bounded immutable bytes via nonblocking stdin while draining stdout and stderr. It reports requested/written byte counts and a transport status in memory. All bytes written is not proof of receipt or task acceptance. Neither prompts in argv/environment nor new raw input persistence are introduced; a child may still echo or transfer input. The future Codex adapter must verify the installed CLI's stdin contract and bind the actual approved input and invocation to the attempt. No real adapter launch, credential handling, containment or durable stdin metadata is established. See [developer evidence](FIRST-INCREMENT.md).

Schema 6 now persists the three input transport metadata fields alongside process observations and exposes them in reports. Historical NULL means unavailable evidence, distinct from NOT_REQUESTED. No prompt content is persisted by this change; no receipt or job acceptance is established. See [developer evidence](FIRST-INCREMENT.md).

## Offline invocation plan and binding (2026-12-17)

The partial Codex adapter prepares a frozen invocation, with fixed documented arguments, bounded UTF-8 prompt bytes for stdin, expected executable/version, workspace, runtime-profile digest and resource limits. The provider-neutral InvocationBinding associates the versioned invocation digest with the exact job, adapter and specification. Schema 7 stores the digest in approval and attempt records; bound approvals reject missing or changed bindings at reservation. Legacy unbound records remain storage evidence only. A future real dispatcher must require a binding, recompute it and revalidate actual identity, approval, profile and isolation at launch. No executable, environment, provider authentication, workspace or profile is verified by offline planning. The prompt is not persisted by this binding; a digest alone cannot reconstruct an invocation. The combined assessment keeps provider and process observations distinct and does not establish receipt, provenance or acceptance. No launch or result-summary persistence is implemented. See [developer evidence](FIRST-INCREMENT.md). Documentation basis: https://learn.chatgpt.com/docs/cli/reference and https://learn.chatgpt.com/docs/non-interactive-mode (observed 2026-12-17).
