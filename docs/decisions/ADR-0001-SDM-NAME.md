# ADR-0001: Development Manager name

[Deutsch](ADR-0001-SDM-NAME.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

**Status:** Accepted by project owner on 2026-12-16.

## Context
Early discussions called the operational component SASD Development Supervisor (SDS). The existing SASD Development Standard also uses SDS. Two different entities sharing the acronym would complicate documentation, agent instructions and traceability. The project owner proposed SASD Development Manager (SDM).

## Alternatives and decision
Supervisor emphasizes process monitoring, Controller emphasizes deterministic control, Orchestrator emphasizes agent coordination, Director suggests strategic authority. Manager encompasses job, process, resource, quota, recovery and orchestration responsibilities without implying strategic authority if explicitly bounded.

Use **SASD Development Manager (SDM)** as confirmed terminology, folder docs/components/sdm. Reserve SDS for SASD Development Standard, except clearly marked historical references. Preserve the existing repository name ASEI and its description. Process supervision remains a function. Do not infer new authority or broader scope from the name.

## Consequences
Update new documents consistently; retain older chat archives unmodified and link historical terms through glossary. No executable command, package name or external naming clearance is established. Revisit only if another naming conflict or a material scope change arises.

