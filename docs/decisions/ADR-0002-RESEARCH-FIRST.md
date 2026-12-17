# ADR-0002: Research before implementation

[Deutsch](ADR-0002-RESEARCH-FIRST.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

**Status:** Working direction; formal build/reuse decision pending.

## Context
Prior strategy research identified overlapping orchestration, governance, recovery and verification projects. Feature descriptions are not yet independently verified. Developing a large platform without testing fit creates avoidable maintenance risk.

## Alternatives
Direct adoption, configuration, upstream contribution, component integration, fork, complete build. No option is excluded a priori.

## Proposal
Phase 0 documents needs, pins candidate revisions, tests comparable workflows, reviews licenses and security, measures resource and operator burden, and produces gap analysis. Prefer proportionate reuse where requirements are satisfied. If gaps remain, define bounded SDM functionality; choose implementation only after owner gate.

## Consequences
No production code or dependency is authorized by the initial documentation. A mock-based evaluation harness may be proposed separately. Phase 0 may conclude that no custom manager is required. Revisit when evidence or priorities materially change.


## Clarification 2026-12-16
The confirmed [two-stage strategy](ADR-0003-TWO-STAGE-STRATEGY.md) limits the first gate to focused research for Stage 1. Broader comparison may continue later. Superseded on 2026-12-17: real Codex from the first slice, no separate mock milestone. Focused research remains, not an exhaustive prerequisite. Build/reuse decision remains pending.

See [ADR-0004](ADR-0004-INCREMENTAL-IMPLEMENTATION.md) for updated implementation direction. Preserve this decision's reuse rationale; the old mock-only milestone is superseded.
