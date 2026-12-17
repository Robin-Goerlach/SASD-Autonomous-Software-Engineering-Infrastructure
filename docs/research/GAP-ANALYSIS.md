# Gap analysis and build-versus-reuse

[Deutsch](GAP-ANALYSIS.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Current conclusion
No unique ASEI capability has been established by reproducible evaluation. A full rewrite is not justified yet. The initial hypothesis is that existing components can be combined with a thin SDM control layer, but direct adoption may prove preferable.

| Hypothesis | Required evidence | Status |
| --- | --- | --- |
| Quota-aware pause/resume differs from API retry | Provider-supported signals and repeatable exhaustion/recovery test | Open |
| Portable cross-agent continuation preserves progress | Same job transferred with artifact and context; independent acceptance | Open |
| Technical Negative Trust exceeds prompt-based controls | Boundary and revocation tests on pinned candidate versions | Open |
| End-to-end requirement evidence is insufficient elsewhere | Traceability reconstruction and protected criteria tests | Open |
| Lightweight local SDM reduces overhead | Measured setup, RAM/CPU/storage/operator effort | Open |

## Decision rubric
Compare adopt as-is, configure, upstream contribution, integrate, fork and build. Mandatory security, authorization and evidence requirements cannot be averaged away by attractive features. Compare cost of closing each demonstrated gap with operational and maintenance burden. A missing measurement is unknown, not zero coverage.

For each SYS requirement record candidate/version, observed evidence, pass/partial/fail/unknown, gap severity, feasible mitigation, estimated effort with uncertainty, licensing and decision owner. If a candidate satisfies all mandatory criteria proportionately, prefer reuse. Approve only a bounded build scope for remaining gaps; no automatic approval of a full platform.

See [system requirements](../requirements/SYSTEM-REQUIREMENTS.md) and [evaluation method](../evaluation/EVALUATION-METHODOLOGY.md).


## Stage 1 decision boundary
The owner confirmed a two-stage delivery. Prioritize real Codex, local durable queue, quota pause/resume, safe restart and protected independent testing. Compare C01/C03/C02/C16 first; a limited build/reuse decision may proceed when these relevant gaps are documented. Multi-agent handover, broad workflow capability and platform expansion are Stage 2 research. See [Stage 1 requirements](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md).

## First-use focus (2026-12-17)
Do not wait for all Stage 1 gaps to be evaluated before the first work order. Compare only the immediate generic process/real Codex/durable state/isolation/verification path with existing components, record licenses/revisions and limitations. Python 3/SQLite selected. Later quota, restore, remote and second-adapter evidence follows real UFC feedback. No claim that all gaps are solved or that a new platform is necessary. See [implementation brief](../strategy/IMPLEMENTATION-BRIEF.md).
