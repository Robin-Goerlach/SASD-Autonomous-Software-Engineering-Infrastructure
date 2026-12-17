# SDM requirements

[Deutsch](REQUIREMENTS.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

| ID | Parent | Proposed requirement |
| --- | --- | --- |
| SDM-01 | SYS-01 | Validate and persist immutable job specification before launch. |
| SDM-02 | SYS-02 | Schedule only eligible authorized jobs; enforce dependency and concurrency constraints. |
| SDM-03 | SYS-03 | Track unique attempt and observable worker identity; reconcile after restart. |
| SDM-04 | SYS-04 | Create verified complete checkpoint record; preserve last valid record on failure. |
| SDM-05 | SYS-05 | Classify provider/local failures and enforce bounded retries and resource budgets. |
| SDM-06 | SYS-06, SYS-15 | Request independent verification tied to exact artifact; do not self-accept. |
| SDM-07 | SYS-07 | Persist auditable transitions with actor, reason, revision and evidence. |
| SDM-08 | SYS-08 | Use capability-aware adapter; handover only after compatibility and authorization. |
| SDM-09 | SYS-09 | Request isolated workspace and enforce policy outside agent. |
| SDM-10 | SYS-10 | Inspect, pause, cancel, escalate and revalidate authorization. |
| SDM-11 | SYS-11 | Observe runtime, local resource use and supported quotas; mark unknown. |
| SDM-12 | SYS-14 | Export structured status and evidence without duplicating project knowledge. |

## Non-goals
No arbitrary shell as public interface, autonomous privilege escalation, automatic merge/release, production operation during Phase 0 or mandatory distributed infrastructure. For each requirement use its parent system test mapping; detailed acceptance depends on the selected implementation.


## First delivery scope
The [Stage 1 requirements](../../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md) specialize this long-term component baseline. SDM-08 initially requires real Codex through generic process control, test doubles only as fixtures, not multiple real providers. SDM-05 includes quota waiting and conservative restart when eligibility is unknown. The pilot requires independent checks and human review. Keep later functionality out of Stage 1 unless explicitly approved.

## Additional scope
SDM-13 (SYS-16): generic process API independent of provider; adapter capability and event normalization. SDM-14 (SYS-17): explicit runtime and environment; detect version drift. SDM-15 (SYS-20): persist and surface blocking DR, no unauthorized continuation. SDM-16 (SYS-19): dispatch disabled during import and uncertain recovery; exclusive ownership. First real UFC use after scoped gates, not full Stage 1. See [implementation brief](../../strategy/IMPLEMENTATION-BRIEF.md).
