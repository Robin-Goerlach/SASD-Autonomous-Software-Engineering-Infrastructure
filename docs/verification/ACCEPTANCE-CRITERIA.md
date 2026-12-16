# Initial acceptance criteria

[Deutsch](ACCEPTANCE-CRITERIA.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Phase 0 decision gate
- AC-00: approved scope, candidate revisions, license/provenance notes, reproducible test protocol, results with limitations, gap analysis and owner build/reuse decision. No untested claim treated as fact.

## First applicable operational milestone (conditional)
| ID | Criterion | Evidence |
| --- | --- | --- |
| AC-01 | Authorized job stored and mock execution bounded | EV-01, EV-02 |
| AC-02 | Invalid transition and missing approval denied | EV-03, EV-16 |
| AC-03 | Worker/manager/host interruption reconciled | EV-04–06 |
| AC-04 | Cancellation and retry limits prevent unauthorized continuation | EV-15 |
| AC-05 | False success and test tampering rejected | EV-11, EV-12 |
| AC-06 | External process limits and isolation validated before real-agent use | EV-13, EV-14, EV-18 |
| AC-07 | Exact revision, policy and evidence reconstructible | EV-17 |
| AC-08 | Real Codex quota/recovery evaluated for Stage 1; multi-agent handover deferred | EV-07–09; EV-10 Stage 2 |

All applicable criteria require an identified revision, environment, independent reviewer/check and documented result. A partially satisfied milestone is not an accepted release. Owner decides scope changes and signs off after evidence review. No criteria are currently passed by ASEI.


## Stage 1 delivery gate
The mock criteria above are intermediate. Stage 1 also requires the real Codex pilot, bounded operation, documented recovery and operator review specified by S1-01–S1-19 in the [Stage 1 requirements](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md). No Stage 1 acceptance solely on mock results. Test unsupported quota signals conservatively; never fabricate availability. Scope changes require owner decision; mandatory security evidence cannot be waived for speed.
