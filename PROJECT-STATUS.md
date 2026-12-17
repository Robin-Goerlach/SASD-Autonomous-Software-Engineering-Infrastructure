# Project status

[Deutsch](PROJECT-STATUS.de.md)

**Baseline:** 17 December 2026 · strategy clarified; bounded implementation started. SQLite job registration and durable attempt intent have developer test evidence; no operational verification.

| Area | State | Evidence / next step |
| --- | --- | --- |
| Repository | Initialized | README and MIT license; initial documentation baseline |
| Mission and scope | Working baseline | Project charter and principles; owner review pending |
| SDM naming | Confirmed | ADR-0001; historical SDS in glossary |
| Two-stage strategy | Confirmed | Stage 1 real usable Codex SDM; Stage 2 experience-driven |
| Candidate survey | Leads identified | Pin revisions and verify source claims |
| Evaluation | Test design | No candidate executions recorded |
| Requirements | Draft | Validate priorities and acceptance criteria |
| Architecture | Conceptual | Compare alternatives; no implementation selected |
| Implementation | Started (partial M01) | JobStore, durable intent, recovery barrier, scoped approvals, direct-child execution, durable process observations, local cancellation, management CLI, tested private preview installation/removal and 68 previously reported developer tests; read-only reference-host assessment with seven focused tests, offline Codex JSONL observation parser, and bounded nonblocking stdin transport; persistent stdin metadata, offline Codex invocation planning/assessment and durable invocation binding (schema 7); read-only runtime file integrity checks; 129 tests, 12 new tests passed in the latest focused run (104/104 in preceding regression run); no integrated dispatch or real agent |
| Security/verification | Draft strategies | No validated boundary or operational acceptance |
| Releases | None claimed | No release authorized |

First implementation evidence: [initial job registration](docs/components/sdm/FIRST-INCREMENT.md).

Next: collect the reference-host report and resolve [DR-0003](docs/decisions/DR-0003-REFERENCE-HOST-CONTAINMENT.md). Review [implementation brief](docs/strategy/IMPLEMENTATION-BRIEF.md), inspect actual host and Codex interface, resolve immediate DRs, approve M01+M02 work order, implement real slice and verify before UFC. No operational readiness claimed. Python 3/SQLite selected; concrete isolation, package/service and provider capabilities remain open.

Python 3 and SQLite selected; Linux first (Rocky/Alma, openSUSE, Debian/Ubuntu, not yet tested). Generic process supervision and provider-specific adapters remain separate; real Codex from the first vertical slice, no standalone mock milestone. UFC is the first development pilot; fake-time is the later remote-test reference. Stage 1 is delivered in usable increments; do not wait for all Stage 1 features before safe first use. Human authority retains strategy, features, requirements and release. Early real use validates architecture; maintainable code, bilingual documentation, tests, installation and clean removal are required from the first applicable increment. [ADR-0004](docs/decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.md).
