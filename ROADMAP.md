# Strategic roadmap

[Deutsch](ROADMAP.de.md)

Updated 2026-12-17 · incremental product delivery, not release dates. [ADR-0004](docs/decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.md).

> ASEI shall multiply our engineering capacity rather than become its largest consumer.

Python 3 and SQLite selected; Linux first (Rocky/Alma, openSUSE, Debian/Ubuntu, not yet tested). Generic process supervision and provider-specific adapters remain separate; real Codex from the first vertical slice, no standalone mock milestone. UFC is the first development pilot; fake-time is the later remote-test reference. Stage 1 is delivered in usable increments; do not wait for all Stage 1 features before safe first use. Human authority retains strategy, features, requirements and release. Early real use validates architecture; maintainable code, bilingual documentation, tests, installation and clean removal are required from the first applicable increment.

| Milestone | Outcome | Gate |
| --- | --- | --- |
| M00 | Focused host/interface/reuse check; bounded work order | Owner approves material DRs and scope |
| M01 + M02 | Generic process interface plus real Codex; SQLite intent/outcome, basic CLI, protected checks, install/remove | Real harmless authorized job; external limits, cancellation, isolation and evidence verified |
| First UFC use | Bounded low-risk real UFC task | Applicable controls independently verified, owner approves; no real disks |
| M03 | Durable queue, status and restart reconciliation | No duplicate/unknown worker launch |
| M04 | Quota classification, waiting and resource policy | Unknown values explicit, no quota bypass |
| M05 | Checkpoint, safe resume, backup/restore | Integrity and recovery tests |
| M06 | Extend independent local build/test and reports | Exact candidate, protected criteria and human review |
| M07 | Remote tests (SSH proposed), fake-time reference | Scoped target, verified artifact, cancellation and result provenance |
| M08–M09 | Target profiles and test matrix | Reproducible target metadata and per-target evidence |
| Stage 2 | Measured expansion, second real adapter (Claude example), portable handover, richer workflows | Provider independence proven; owner decisions |
 
M numbers are proposed planning labels, not versions. Split/reorder by dependency; safeguards for applicable operations precede real use. Full Stage 1 acceptance is separate from early UFC use. Mocks are test fixtures only. Document uninstall from first installable increment; migration/rollback automation as demand warrants. Deferred: full toolchain provisioning, database servers concept, GUI, cluster/HA, Windows/macOS, PIMS integration; no autonomous releases or strategic planning. Existing CI/CD complements remote tests. Feedback and failed assumptions feed back into requirements/ADRs.

See [implementation brief](docs/strategy/IMPLEMENTATION-BRIEF.md), [Stage 1 requirements](docs/requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md), [lifecycle](docs/operations/INSTALLATION-LIFECYCLE.md).
