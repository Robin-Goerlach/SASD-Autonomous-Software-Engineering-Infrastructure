# Stakeholder requirements (Lastenheft)

[Deutsch](STAKEHOLDER-REQUIREMENTS.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Requirement status and priorities
All IDs below are proposed baseline requirements. M = mandatory for the first applicable operational capability, H = high priority after foundation, F = future. Phase 0 must test fit before deciding implementation.

| ID | Priority | Need | Observable success |
| --- | --- | --- | --- |
| ST-01 | M | Delegate bounded development work without manual process babysitting. | An authorized job produces a candidate and status. |
| ST-02 | M | Preserve progress after interruption. | Restart recovers a known state without unauthorized duplicate execution. |
| ST-03 | M | Control authority and cost. | Unauthorized actions and exhausted budgets stop work. |
| ST-04 | M | Verify results independently. | False success fails acceptance. |
| ST-05 | M | Trace development to approved requirements. | Reconstruct requirement, revision, checks and decision. |
| ST-06 | H | Handle quota and provider interruptions. | Classify exhaustion; pause and conditionally resume. |
| ST-07 | M | Avoid vendor/model/agent lock-in. | Real Codex through replaceable contract, generic core independent; later second real adapter demonstrates portability. |
| ST-08 | M | Protect projects and secrets. | Cross-project and protected-store access denied in tests. |
| ST-09 | M | Retain human intervention. | Owner can inspect, cancel, revoke or decide escalations. |
| ST-10 | H | Limit operational complexity. | Local Linux setup, measured resource footprint. |
| ST-11 | H | Reuse existing software where fit is demonstrated. | Reproducible comparison and justified decision. |
| ST-12 | F | Expand to other platforms and teams. | Platform/worker interfaces designed without imposing MVP scope. |
| ST-13 | H | Integrate SASD standards and project knowledge. | Versioned requirements, policies and evidence exchange without duplicating PIMS. |
| ST-14 | M | Controlled installation, maintenance, migration and clean removal; preserve shared resources. | Inventory, uninstall/reinstall, restore and eventual migration evidence. |

## Acceptance and change control
For each requirement specify the applicable phase, owner, verification method, and objective evidence before approval. Conflicts and tradeoffs go to owner review. Requirement changes create a new baseline; never silently change acceptance criteria of an active job. See [system requirements](SYSTEM-REQUIREMENTS.md).


## Delivery staging
The confirmed [Stage 1 Lastenheft](STAGE-1-STAKEHOLDER-REQUIREMENTS.md) refines these long-term needs into a practical local Codex pilot. Its S1 requirements and acceptance gates govern proposed first-delivery scope; the broader baseline remains for Stage 2. Individual requirements are drafts.

Early real use of UFC is a separate scoped gate before full Stage 1; provider independence and lifecycle are first-class needs. See [ADR-0004](../decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.md).
