# Autonomy and authorization model

[Deutsch](AUTONOMY-MODEL.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

| Level | Allowed scope | Gate |
| --- | --- | --- |
| L0 | Human-managed work | Normal project rules |
| L1 | AI assists individual directed tasks | Human reviews action and output |
| L2 | SDM executes approved bounded jobs | Persisted approval, enforced limits, separate verification |
| L3 | Chains approved jobs and limited corrections | Verified dependencies, retry caps and escalation |
| L4 | Plans within delegated scope | Validated policy enforcement and revocation, independent oversight |

L2 is the first proposed operational goal. No unrestricted level exists.

## Authorization lifecycle
An authorization identifies actor, project, job revision, allowed actions/resources, constraints, expiry, approver and evidence. Validate before execution and again after pause, handover, revision change or revocation. A missing, stale or conflicting authorization blocks the action. Cancellation must prevent new side effects and terminate authorized workers safely where possible; record unresolved external actions.

## Approval matrix
Owner: project scope, budget changes, exceptions, policy, phase gate and releases. Delegated manager: scheduling and bounded retry under policy. Agent: implementation within approved workspace. Independent verifier: evaluates candidate against criteria. Acceptance authority: approves exact candidate where required. No component authorizes its own privilege escalation.

Apply ethical and privacy constraints before transferring data or tasks. If criteria or owner authority are ambiguous, record a blocked state and ask for resolution.


## Strategic, tactical and operational authority
Strategic (reserved): projects, objectives, features, requirements, priorities, major architecture, ethics, security, budget and releases. Tactical: AI may propose work breakdown, dependencies, tests and solutions within an approved work package; material deviations require a DR. Operational: SDM schedules, supervises, checkpoints, recovers and verifies authorized work. L4 is limited to already delegated planning, never new product goals. No self-training requirement, self-directed evolution, self-granted privilege or automatic self-deployment; ASEI-as-project follows normal separate candidate and human approval. Agent/provider choice and data transfer require recorded authority. See [Decision Requests](../strategy/IMPLEMENTATION-BRIEF.md#decision-requests-dr) and [ADR-0004](../decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.md).
