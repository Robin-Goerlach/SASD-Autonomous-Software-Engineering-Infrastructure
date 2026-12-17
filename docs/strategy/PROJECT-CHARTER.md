# ASEI Project Charter

[Deutsch](PROJECT-CHARTER.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Purpose
ASEI investigates and develops an infrastructure for controlled, persistent, resource-aware autonomous AI-assisted engineering. The problem is continuity and trust across development activities, not a shortage of generated code. The original motivation includes interruption by quotas and unreliable self-reported completion.

## Stakeholders and outcomes
The project owner controls scope and authorization; developers and operators need observable jobs, predictable costs and recovery; reviewers need independently reproducible evidence; users of resulting software need reliable, maintainable products. A successful outcome is a demonstrable end-to-end workflow that advances approved requirements and survives expected interruptions, with bounded cost and human intervention where necessary.

## Scope
Initial research and eventual operation on Linux. SDM is the confirmed operational manager, not the complete infrastructure. Include agent interfaces, persistent jobs, resource policies, recovery, independent verification, authorization and evidence. Later Windows/macOS support, including selected older macOS, is architectural intent only. Exclude own model training, replacement of PIMS, unrestricted self-modification, unauthorized releases and provider quota evasion.

## Deliverables and gates
The owner confirmed the two-stage strategy and refined it on 2026-12-17: Python 3/SQLite, generic process control and real Codex from the first vertical slice. UFC is first pilot; safe early use precedes full Stage 1 acceptance. No standalone mock. Stage 1 subsequently includes fake-time remote tests; Stage 2 expands from measured experience. Focused reuse check, human work-order approval and applicable security/evidence gates remain. See [ADR-0004](../decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.md).

> ASEI shall multiply our engineering capacity rather than become its largest consumer.

## Constraints and success
Maintain human decision rights, ethical boundaries, traceability, protected verification criteria and proportionate infrastructure. Measure completed accepted requirements, recovery success in documented fault scenarios, policy violations prevented, operator interventions, and resource expenditure. Establish quantitative targets after a measured baseline; do not invent performance guarantees.

## Governance
The owner approves scope, phase transitions, major dependencies, security policy and release decisions. Record proposals and decisions in ADRs. Revisit this charter when the problem or boundaries change, not whenever a tool changes. Research failure or justified adoption of an existing solution is an acceptable outcome.

See [principles](ENGINEERING-PHILOSOPHY.md), [roadmap](../../ROADMAP.md), [stakeholder requirements](../requirements/STAKEHOLDER-REQUIREMENTS.md).

## Governance, portability and lifecycle clarification
Autonomy is execution, not purpose. Human authority retains strategy, objectives, feature selection, requirements, priorities, material architecture/security decisions and release. Separate provider adapters from core; portable job/evidence state, no assumed portable sessions. Build incrementally, document continuously, validate assumptions through real use, record corrective decisions. Clean install/removal, data preservation, backup/restore and eventual migration are lifecycle needs. See [implementation brief](IMPLEMENTATION-BRIEF.md) and [lifecycle](../operations/INSTALLATION-LIFECYCLE.md). No blanket implementation authorization.
