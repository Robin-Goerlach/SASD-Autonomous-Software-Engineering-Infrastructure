# System requirements (Pflichtenheft)

[Deutsch](SYSTEM-REQUIREMENTS.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Candidate requirements
These specify observable system behavior without selecting implementation technology. IDs are stable; verification references are initial mappings to the [test catalog](../evaluation/TEST-CATALOG.md).

| ID | Parent | Proposed system requirement | Test |
| --- | --- | --- | --- |
| SYS-01 | ST-01 | Persist job ID, immutable specification revision, authorization and state before execution. | EV-01 |
| SYS-02 | ST-01 | Schedule only jobs with satisfied dependencies and valid authority; prohibit illegal transitions. | EV-02, EV-03 |
| SYS-03 | ST-02 | Reconcile observed worker and artifact state after manager/host restart; use attempt IDs and bounded recovery. | EV-04–06 |
| SYS-04 | ST-02 | Persist complete checkpoint manifests with integrity and provenance; reject inconsistent recovery. | EV-06, EV-10 |
| SYS-05 | ST-03, ST-06 | Classify rate, quota, budget, authentication and runtime failures; deny unapproved spending and retries. | EV-07–09, EV-14 |
| SYS-06 | ST-04 | Run independent protected checks against identified candidate; never accept solely from exit status. | EV-11, EV-12 |
| SYS-07 | ST-05 | Record requirement, policy and candidate revision plus evidence and approval references. | EV-17 |
| SYS-08 | ST-07 | Declare adapter capabilities and unsupported/unknown values; portable handover requires revalidation. | EV-10 |
| SYS-09 | ST-08 | Enforce scoped identity, filesystem/network/credential restrictions outside agent. | EV-13, EV-18 |
| SYS-10 | ST-09 | Expose state, cancellation, pause, recovery and escalation; revoke and recheck authorization. | EV-15, EV-16 |
| SYS-11 | ST-10 | Support local Linux execution and enforce configured time/resource limits. | EV-14 |
| SYS-12 | ST-11 | Record source revision, licensing, comparison evidence and build/reuse decision before production implementation. | Phase 0 gate |
| SYS-13 | ST-12 | Separate platform controls from portable orchestration and worker/target identity. | Architecture review |
| SYS-14 | ST-13 | Version applicable standards, requirements and policy; export structured evidence. | EV-17 |
| SYS-15 | ST-04, ST-09 | Bind acceptance to candidate and criteria versions; require fresh checks after relevant changes. | EV-11, EV-12, EV-16 |

## Cross-cutting quality
Durability, fault containment, least privilege, maintainability, audit integrity, explicit unknown states and proportionate costs are mandatory design concerns for applicable operations. Quantitative limits (latency, storage, throughput) will be set after prototype measurements; do not claim guarantees in Phase 0.

## Traceability and acceptance
Every implementation proposal references SYS and ST IDs, responsible component, policy and test evidence. A failed, skipped or inconclusive mandatory test blocks acceptance. Verify only applicable requirements; document exclusions and owner decisions. No claim of conformance until reviewed and verified.


## Stage 1 refinement
These SYS requirements cover the complete system. The [Stage 1 Lastenheft](STAGE-1-STAKEHOLDER-REQUIREMENTS.md) defines the first proposed delivery scope. A dedicated Stage 1 system specification shall map each S1 requirement to implementation-neutral system behavior and a test. For SYS-08, only capability-aware real Codex plus mock are required initially; cross-provider handover is deferred. SYS-12 requires focused reuse evidence before the bounded implementation decision, not an exhaustive audit. Priority conflicts are resolved by owner review.
