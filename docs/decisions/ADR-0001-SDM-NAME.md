# ADR-0001: Development Manager working name

[Deutsch](ADR-0001-SDM-NAME.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

**Status:** Proposed; owner confirmation pending.

## Context
Early discussions called the operational component SASD Development Supervisor (SDS). The existing SASD Development Standard also uses SDS. Two different entities sharing the acronym would complicate documentation, agent instructions and traceability. The project owner proposed SASD Development Manager (SDM).

## Alternatives and proposal
Supervisor emphasizes process monitoring, Controller emphasizes deterministic control, Orchestrator emphasizes agent coordination, Director suggests strategic authority. Manager encompasses job, process, resource, quota, recovery and orchestration responsibilities without implying strategic authority if explicitly bounded.

Use **SASD Development Manager (SDM)** as current working terminology, folder docs/components/sdm, pending owner confirmation. Reserve SDS for SASD Development Standard, except clearly marked historical references. Preserve the existing repository name ASEI and its description. Process supervision remains a function. Do not infer new authority or broader scope from the name.

## Consequences
Update new documents consistently; retain older chat archives unmodified and link historical terms through glossary. No executable command, package name or external naming clearance is established. Revisit if owner rejects or another internal conflict is discovered.

