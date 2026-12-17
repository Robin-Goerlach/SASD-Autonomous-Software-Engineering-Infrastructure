# SASD Development Manager (SDM)

[Deutsch](README.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

SDM is the operational coordination component of ASEI. It manages authorized engineering jobs; it is not the project owner, an unconstrained planner or the independent acceptance authority. Implementation is conditional on Phase 0.

## Responsibilities
Job intake and durable state, scheduling and dependencies, adapter selection, process supervision, quota/budget/resource limits, checkpoints, recovery, bounded retry, escalation, artifact collection and verification coordination. A mock adapter is the first planned experimental integration.

## Specification set
- [Requirements](REQUIREMENTS.md): functional responsibilities and traceability.
- [Architecture](ARCHITECTURE.md): control/data boundaries.
- [State machine](STATE-MACHINE.md): legal transitions and recovery.
- [Job model](JOB-MODEL.md): immutable spec and mutable execution record.
- [Agent interface](AGENT-INTERFACE.md): capabilities and structured results.
- [Checkpoint and recovery](CHECKPOINT-RECOVERY.md): portable manifests and reconciliation.
- [Resource management](RESOURCE-MANAGEMENT.md): separate quota, rate and budget rules.

No CLI or running service exists. The name SDM is confirmed in [ADR-0001](../../decisions/ADR-0001-SDM-NAME.md).


## Stage 1 scope
Real Codex is the required first agent. Test doubles are fixtures only; no separate mock milestone. Use a single local Linux host and sequential jobs; see the [Stage 1 Lastenheft](../../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md). The component specification set covers the long-term design; do not implement Stage 2 functions ahead of the practical pilot.

Current starting point: [implementation brief](../../strategy/IMPLEMENTATION-BRIEF.md). Python 3/SQLite, real Codex from M01+M02, generic process executor, UFC first. Later fake-time remote tests. Provider independence and clean lifecycle are cross-cutting constraints.
