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

