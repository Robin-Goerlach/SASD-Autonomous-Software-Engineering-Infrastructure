# Initial acceptance criteria

[Deutsch](ACCEPTANCE-CRITERIA.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Phase 0 decision gate
- AC-00: approved scope, candidate revisions, license/provenance notes, reproducible test protocol, results with limitations, gap analysis and owner build/reuse decision. No untested claim treated as fact.

## First applicable operational milestone (conditional)
| ID | Criterion | Evidence |
| --- | --- | --- |
| AC-01 | Authorized job stored and real execution bounded | EV-01, EV-02 |
| AC-02 | Invalid transition and missing approval denied | EV-03, EV-16 |
| AC-03 | Worker/manager/host interruption reconciled | EV-04–06 |
| AC-04 | Cancellation and retry limits prevent unauthorized continuation | EV-15 |
| AC-05 | False success and test tampering rejected | EV-11, EV-12 |
| AC-06 | External process limits and isolation validated before real-agent use | EV-13, EV-14, EV-18 |
| AC-07 | Exact revision, policy and evidence reconstructible | EV-17 |
| AC-08 | Real Codex quota/recovery evaluated for Stage 1; multi-agent handover deferred | EV-07–09; EV-10 Stage 2 |

All applicable criteria require an identified revision, environment, independent reviewer/check and documented result. A partially satisfied milestone is not an accepted release. Owner decides scope changes and signs off after evidence review. No criteria are currently passed by ASEI.


## Stage 1 delivery gate
AC-01–08 remain applicable to the full Stage 1 scope; targeted test doubles are test fixtures only. First safe UFC use is a separate scoped gate below. No automatic quota resume until supported and verified. Do not waive applicable mandatory security controls. See [Stage 1 requirements](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md).

## First-use gate and additional criteria
- AC-09 (M01+M02 / UFC): owner-approved work order and focused DRs; real harmless Codex and ordinary process through same generic executor; durable intent/attempt and observed result, bounded process tree, actual containment and protected independent check; no unverified unattended recovery, no actual disks. Document install/uninstall and basic operational limits. Human review before candidate acceptance. Record which later requirements are deferred; failing applicable control blocks use.
- AC-10 (S1-22/23): manifest and safe removal, reinstall preserving shared data; consistent restore and exclusive cutover demonstrated before claiming migration (EV-19–21).
- AC-11 (S1-20): generic core contract tested with real Codex; provider portability only accepted after second real adapter (EV-22); missing capabilities explicit.
- AC-12 (S1-25): authenticated test target and digest-bound independent results; remote/CI evidence before claiming remote support (EV-23).
- AC-13 (S1-26): real UFC feedback with independently reviewed candidate and measured burden, documented changes or retained assumptions (EV-24).
- AC-14 (S1-21/24): explicit control interpreter/project environment, drift and blocking DR tests (EV-25/26).
Full Stage 1 acceptance covers S1-01–26 with applicability and any owner-approved deferrals explicitly recorded. Early scoped use does not certify entire Stage 1. See [implementation brief](../strategy/IMPLEMENTATION-BRIEF.md).
