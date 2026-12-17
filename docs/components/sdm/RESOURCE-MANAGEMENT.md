# Resource and quota management

[Deutsch](RESOURCE-MANAGEMENT.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Resource dimensions
Distinguish local CPU/memory/storage/process/runtime constraints, provider request/token rate, subscription quota, monetary budget, concurrent work and energy/operational cost. Record scope (job/project/provider), unit, limit, observed usage, source, timestamp, uncertainty and next eligible time if known. Unknown must not be interpreted as unlimited or zero.

| Event | Policy action |
| --- | --- |
| Local limit | Executor throttles or terminates per policy; preserve safe checkpoint if feasible |
| Rate limit | Respect provider retry guidance; capped backoff and attempts |
| Subscription exhaustion | Pause/block; no probing loop or bypass; resume after supported availability signal and authority check |
| Cost budget | Stop new chargeable work; account for reserved/in-flight and delayed reports |
| Auth failure | Block and request owner intervention |
| Unknown critical usage | Fail closed where required; otherwise explicit conservative policy |
| Retry cap | Block/escalate rather than loop |

Before scheduling reserve authorized allowance; account for observed consumption and release unused reservation after reconciliation. Do not claim hard cost enforcement where provider reports are delayed. Verify actual external enforcement for local limits. Never switch providers solely to evade usage rules; handover requires authorized compatible provider and data policy.

## Research
Investigate supported Codex quota and structured event interfaces; distinguish subscription vs API. Simulate exhaustion with targeted fixtures alongside real integration; verify actual provider signals separately. Measure idle and active footprint on Linux; establish thresholds after evidence. No quota reset prediction, cost estimate or provider policy guarantee is claimed.


## Adapter boundary and early use
Generic local limits are enforced by the executor; provider-specific usage/eligibility observations come from adapters with units, freshness, scope and evidence. No global equivalent quota assumed. Record missing/unsupported capability; conservative blocked/manual resume if unknown. For first bounded real UFC use, unsupported automatic quota handling is not a license to retry; stop and report, no new paid calls without approval. Use real feedback to set budgets and reduce operational overhead.
