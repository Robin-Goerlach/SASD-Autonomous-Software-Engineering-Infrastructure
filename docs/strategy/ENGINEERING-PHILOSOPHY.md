# Engineering philosophy

[Deutsch](ENGINEERING-PHILOSOPHY.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

> Expand autonomy without sacrificing control, accountability or traceability.

| ID | Principle and design consequence | Counterexample to reject |
| --- | --- | --- |
| P01 | Human governance: authorization is scoped, revocable and linked to decisions. | An agent grants itself merge access. |
| P02 | Independent verification: protect criteria and run checks separately on the exact candidate. | A developer reports success after changing tests. |
| P03 | Negative Trust: derive limited trust from current evidence and revalidate on change. | Trust every file in an approved repository. |
| P04 | Persistence: store state outside ephemeral sessions; maintain transactional transitions. | A chat is the only progress record. |
| P05 | Recoverability: reconcile actual state and side effects before bounded retry. | Blindly rerun a partially completed operation. |
| P06 | Evidence: connect each acceptance claim to requirements and artifacts. | Measure success by generated lines. |
| P07 | Agent independence: expose capability differences, keep portable artifacts. | Assume all providers report quota or resume sessions. |
| P08 | Resource awareness: constrain execution, budget and retry; measure waste. | Retry forever after exhaustion. |
| P09 | Ethics: apply project-specific constraints and review unresolved conflicts. | Treat technical feasibility as approval. |
| P10 | Evolution: use existing capabilities, add complexity only for measured need. | Build a cluster before proving a local job. |

## Strategic capacity principle (confirmed)

**ASEI shall multiply our engineering capacity rather than become its largest consumer.** Compare benefit with development, operation and maintenance burden. Defer unnecessary features to Stage 2; safety, independent verification and human governance remain minimum conditions.

## Application
Use these principles as review questions on requirements, ADRs and evaluation plans. A conflict (e.g. continuity versus revoked authorization) is resolved in favor of safety and explicit authority, not uninterrupted operation. Record the competing objectives, alternatives and evidence. The principles do not prescribe a language, database or vendor.

Five maxims: Autonomy is delegated, not assumed. Trust is earned through evidence. Execution is not verification. Interruption must not mean loss of progress. Completion must be demonstrated, not claimed.

