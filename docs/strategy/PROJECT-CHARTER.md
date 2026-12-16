# ASEI Project Charter

[Deutsch](PROJECT-CHARTER.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Purpose
ASEI investigates and develops an infrastructure for controlled, persistent, resource-aware autonomous AI-assisted engineering. The problem is continuity and trust across development activities, not a shortage of generated code. The original motivation includes interruption by quotas and unreliable self-reported completion.

## Stakeholders and outcomes
The project owner controls scope and authorization; developers and operators need observable jobs, predictable costs and recovery; reviewers need independently reproducible evidence; users of resulting software need reliable, maintainable products. A successful outcome is a demonstrable end-to-end workflow that advances approved requirements and survives expected interruptions, with bounded cost and human intervention where necessary.

## Scope
Initial research and eventual operation on Linux. SDM is the proposed operational manager, not the complete infrastructure. Include agent interfaces, persistent jobs, resource policies, recovery, independent verification, authorization and evidence. Later Windows/macOS support, including selected older macOS, is architectural intent only. Exclude own model training, replacement of PIMS, unrestricted self-modification, unauthorized releases and provider quota evasion.

## Deliverables and gates
Phase 0 delivers versioned stakeholder/system requirements, comparison of existing solutions, reproducible evaluation, gap analysis and a reasoned adoption/integration/build decision. No production implementation is authorized by this charter draft. Phase 1, if approved, delivers a small Linux workflow with mock agent and independently checked result. Subsequent autonomy depends on verified controls.

## Constraints and success
Maintain human decision rights, ethical boundaries, traceability, protected verification criteria and proportionate infrastructure. Measure completed accepted requirements, recovery success in documented fault scenarios, policy violations prevented, operator interventions, and resource expenditure. Establish quantitative targets after a measured baseline; do not invent performance guarantees.

## Governance
The owner approves scope, phase transitions, major dependencies, security policy and release decisions. Record proposals and decisions in ADRs. Revisit this charter when the problem or boundaries change, not whenever a tool changes. Research failure or justified adoption of an existing solution is an acceptable outcome.

See [principles](ENGINEERING-PHILOSOPHY.md), [roadmap](../../ROADMAP.md), [stakeholder requirements](../requirements/STAKEHOLDER-REQUIREMENTS.md).
