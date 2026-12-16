# SASD Development Manager (SDM)

[Deutsch](README.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

SDM is the proposed operational coordination component of ASEI, formerly Development Supervisor. It manages authorized engineering jobs; it is not the project owner, an unconstrained planner or the independent acceptance authority. Implementation is conditional on Phase 0.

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

No CLI or running service exists. The acronym SDM is a working proposal recorded in [ADR-0001](../../decisions/ADR-0001-SDM-NAME.md).

