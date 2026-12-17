# ADR-0003: Two-stage strategy and capacity principle

[Deutsch](ADR-0003-TWO-STAGE-STRATEGY.de.md)

**Status:** Accepted on 2026-12-16; refined on 2026-12-17 by [ADR-0004](ADR-0004-INCREMENTAL-IMPLEMENTATION.md), which supersedes the independent mock milestone. Historical rationale retained below; work orders still require approval.

## Context and decision
A full ASEI platform before operational use delays learning and risks consuming scarce development capacity. The owner confirmed two product stages and the principle: **ASEI shall multiply our engineering capacity rather than become its largest consumer.**

Stage 1 is a small practical Linux SDM with real Codex, durable queue, process supervision, quota-aware interruption and recovery, CLI, independent tests and human control. Mock is an intermediate test tool. Stage 2 expands from measured experience; no premature dashboard, complex graph, distributed cluster, multiple real providers or additional platform is required.

## Alternatives and consequences
Rejected as initial strategy: broad platform first, mock-only first delivery, exhaustive full-market audit before a bounded implementation decision. Retain focused Phase 0 research, reuse consideration and owner approval; security and independent verification cannot be sacrificed for speed. Existing broad requirements remain long-term goals; [Stage 1 requirements](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md) define proposed first scope. Track operator effort and real accepted tasks before expansion. No production code, tool choice or release authorized by this decision.
