# Architecture and strategic decision register

[Deutsch](README.de.md)

| ID | Decision | Status |
| --- | --- | --- |
| [ADR-0001](ADR-0001-SDM-NAME.md) | SDM name instead of SDS | Accepted |
| [ADR-0002](ADR-0002-RESEARCH-FIRST.md) | Research-first and reuse evaluation | Working direction; owner gate pending |
| [ADR-0003](ADR-0003-TWO-STAGE-STRATEGY.md) | Two-stage strategy and capacity principle | Accepted, refined by ADR-0004 |
| [ADR-0004](ADR-0004-INCREMENTAL-IMPLEMENTATION.md) | Incremental real implementation, human governance, provider independence | Accepted direction |

## Decision format
Each ADR records title, date, status, context, constraints, alternatives, proposal/decision, consequences, evidence, approval and reconsideration trigger. Statuses: proposed, accepted, rejected, superseded. Preserve rejected/superseded decisions with links; do not silently rewrite history. Acceptance requires recorded owner approval for material decisions.

Open: focused reuse/build scope, concrete adapter protocol, Python baseline/packaging, SQLite schema and backup, containment and project-user delegation, service/host and resource limits, exact UFC job, provider capability and quotas. Python 3 and SQLite selected; other choices are not ratified by examples. See [DR process](../strategy/IMPLEMENTATION-BRIEF.md#decision-requests-dr).

## Open Decision Requests

| ID | Question | Status |
| --- | --- | --- |
| [DR-0003](DR-0003-REFERENCE-HOST-CONTAINMENT.md) | Reference host and candidate containment boundary for first real execution | Proposed; owner decision and host evidence pending |
