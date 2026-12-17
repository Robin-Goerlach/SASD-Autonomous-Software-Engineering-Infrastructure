# System requirements (Pflichtenheft)

[Deutsch](SYSTEM-REQUIREMENTS.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Candidate requirements
These specify observable system behavior. Python 3 and SQLite are selected; exact mechanisms remain subject to work-order review. IDs are stable; verification references are initial mappings to the [test catalog](../evaluation/TEST-CATALOG.md).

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
These SYS requirements cover the complete system. The [Stage 1 Lastenheft](STAGE-1-STAKEHOLDER-REQUIREMENTS.md) defines the first proposed delivery scope. A dedicated Stage 1 system specification shall map each S1 requirement to implementation-neutral system behavior and a test. For SYS-08, real Codex through a capability-aware contract is required initially; test doubles only as fixtures; cross-provider handover is deferred. SYS-12 requires focused reuse evidence before the bounded implementation decision, not an exhaustive audit. Priority conflicts are resolved by owner review.

## Additional system requirements and traceability
| ID | Parent | Requirement | Test |
| --- | --- | --- | --- |
| SYS-16 | ST-07, S1-20 | Generic process API independent of provider; adapter registry, normalized events/usage, explicit unsupported/unknown; provider-specific session refs isolated. | EV-22 |
| SYS-17 | ST-08, S1-21 | Explicit control interpreter, allowlisted project execution environment and identity; pin resolved tool versions and detect relevant drift. | EV-18, EV-25 |
| SYS-18 | ST-14, S1-22 | Manifest owned/preexisting/shared resources; side-effect-free removal plan, default retain user data, no shared dependency deletion. | EV-19, EV-20 |
| SYS-19 | ST-14, S1-23 | Versioned consistent backup/restore, exclusive migration cutover and reauthorization before dispatch. | EV-21 |
| SYS-20 | ST-09, S1-24 | Persist blocking decision requests and authority; deny strategic scope expansion or self-deployment. | EV-16, EV-26 |
| SYS-21 | ST-12, S1-25 | Target identity, artifact digest and protected test provenance for local/remote/CI runs; explicit uncertainty on disconnect. | EV-23 |
| SYS-22 | ST-11, S1-26 | Measure real pilot results and capture feedback/decision records, not generated-code count. | EV-24 |
 
See [implementation brief](../strategy/IMPLEMENTATION-BRIEF.md) for first-use scope and [ADR-0004](../decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.md). Complete Stage 1 is not a prerequisite for a verified bounded UFC job. No claim of passing any test.
