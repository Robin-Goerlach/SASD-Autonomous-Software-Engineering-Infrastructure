# Strategic roadmap

[Deutsch](ROADMAP.de.md)

Confirmed two-stage strategy · 2026-12-16. Milestones, not release dates.

> ASEI shall multiply our engineering capacity rather than become its largest consumer.

The owner confirmed a two-stage strategy on 2026-12-16: Stage 1 is a small genuinely usable Linux SDM with real Codex, a persistent queue, quota handling, recovery, CLI and independent testing. The mock agent is an intermediate milestone, not Stage 1 acceptance. Stage 2 expands ASEI based on practical experience. Focused reuse research precedes a bounded owner implementation decision; an exhaustive audit of every candidate is not required. Security, human control and independent verification remain prerequisites for operational use.

| Stage | Milestone | Exit gate |
| --- | --- | --- |
| 1 | A — Focused Phase 0 | Requirements, prioritized candidates and Codex interface, targeted gap analysis, bounded owner build/reuse decision |
| 1 | B — Mock vertical slice | Persistent lifecycle, CLI, controlled execution, recovery and independent lab tests |
| 1 | C — Real Codex | Supported adapter, structured events, quota pause/resume, verified isolation and limits |
| 1 | D — Practical pilot | Real low-risk SASD job, independent checks, human review, operations docs, value measurement and owner acceptance |
| 2 | Expansion | Additional agents, portable handover, complex workflows, advanced governance, integrations and platforms when justified |

Phase 0 prepares Stage 1, not a separate prolonged product stage. Defer GUI, Kubernetes, HA, Windows/macOS, self-modification and automatic releases. Refine Stage 2 from measured experience. See [Stage 1 requirements](docs/requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md) and [comparison dossier](docs/research/COMPARABLE-REPOSITORIES.md).
