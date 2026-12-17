# SDM job state machine

[Deutsch](STATE-MACHINE.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Proposed transitions
This is a candidate model for review, not a running implementation. Every transition records job revision, attempt, prior/new state, actor, reason, policy and time. Atomic compare-and-set rejects stale updates.

| From | To | Preconditions |
| --- | --- | --- |
| CREATED | WAITING / READY / BLOCKED | Valid spec; dependencies and authorization assessed |
| WAITING | READY / BLOCKED | Dependencies fulfilled or failure requires decision |
| READY | RUNNING | Valid authority, limits and workspace; durable attempt before launch |
| RUNNING | VERIFYING | Worker settled, candidate identified; not merely claimed |
| RUNNING / VERIFYING | PAUSED / RECOVERY_REQUIRED / BLOCKED | Classified interruption, uncertain state or escalation |
| VERIFYING | AWAITING_APPROVAL / COMPLETED | All applicable checks pass, approval condition determined |
| VERIFYING | BLOCKED / FAILED | Failed or missing mandatory evidence; correction requires bounded authorization |
| AWAITING_APPROVAL | COMPLETED / BLOCKED | Exact candidate approved or rejected/stale |
| PAUSED / RECOVERY_REQUIRED / BLOCKED | WAITING / READY / VERIFYING | Reconciliation, valid scope, limits and authority; state-specific safe continuation |
| Nonterminal | CANCELLED | Cancellation authority; no further dispatch; unresolved side effects tracked |
| Nonterminal | FAILED | Terminal unrecoverable condition or exhausted authorized retries |

COMPLETED, FAILED and CANCELLED are terminal. Reopening requires a new job or explicitly defined new revision/attempt workflow; no implicit resurrection. Cancellation of an active process may require a pending cancellation record until termination is observed; do not represent termination as confirmed before observation.

## Invariants
One active execution attempt per job unless explicit parallel subjobs exist. Only an independently verified identified candidate with required approval reaches COMPLETED. Missing authority or unknown dangerous side effects block. Restart reconciles actual worker identity and artifact state. Retry creates a new attempt and consumes the applicable budget. Detailed event/state transitions and concurrency tests must be ratified before code.


## Stage 1 quota state
Stage 1 requires visible WAITING_FOR_QUOTA (explicit state or typed PAUSED reason). On a supported quota-exhaustion signal, persist cause, checkpoint and known eligibility time/source or UNKNOWN; do not dispatch affected work. Resume only after supported eligibility evidence or explicit authorized operator action, with policy/budget/job revision revalidation and reconciliation. QUEUED is a presentation grouping of CREATED/WAITING/READY, not a bypass of authorization. See S1-06–S1-10 in the [Stage 1 requirements](../../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md).

## Incremental and lifecycle invariants
Before first real use, persist intent and a unique attempt; a crash between intent and launch/observation becomes RECOVERY_REQUIRED and prohibits blind retry. Use explicit pending cancellation until process disposition is known. A blocking DR is a typed BLOCKED reason; only a recorded authorized decision and revalidation enables continuation. Migration/import remains globally dispatch-disabled until exclusive ownership and reconciliation. Provider change creates a new attempt; no implicit session portability. First increment may require manual recovery but cannot falsely assert continuity. See [implementation brief](../../strategy/IMPLEMENTATION-BRIEF.md).
