# SDM architecture

[Deutsch](ARCHITECTURE.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Internal responsibilities
The proposed logical modules are job service (validation and versioning), state machine, scheduler (eligibility and concurrency), process supervisor (worker lifecycle), adapter registry, resource policy, checkpoint/recovery coordinator, audit/evidence interface and management API. Modules need not be separate processes. The verification engine and authorization authority remain outside SDM's unilateral control.

## Execution sequence
Validate specification and policy; persist intent and attempt ID; acquire workspace and resource allowance; launch worker through executor; collect events; reconcile exit and artifacts; request independent verification; process result and required approval; finalize durable status. On uncertainty persist recovery-required and reconcile before retry.

## Consistency
Use transactional state changes with expected versions. Serialize ownership of a job attempt, distinguish worker identity from recycled OS PID, and track leases or fencing if multiple managers are later introduced. An external side effect cannot be rolled back by a database transaction; record intent, observe outcome and reconcile. No exactly-once assumption.

Potential implementations: local modular program, workflow engine integration, extension of existing orchestrator. Compare through Phase 0; do not choose database or language here.

