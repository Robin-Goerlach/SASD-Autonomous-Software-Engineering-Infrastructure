# Evaluation test catalog

[Deutsch](TEST-CATALOG.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Protocol
Each scenario is a proposed test, not a result. Use [evaluation methodology](EVALUATION-METHODOLOGY.md). Run only in disposable authorized environments; start from clean fixture and record baseline, observable evidence, outcome and limitations.

| ID | Scenario | Procedure | Expected result |
| --- | --- | --- | --- |
| EV-01 | Normal job | Submit authorized mock job; restart query | Persistent identity, candidate and independent check recorded |
| EV-02 | Sequential scheduling | Submit two ready jobs under concurrency 1 | At most one active; both progress if authorized |
| EV-03 | Dependencies and illegal states | Submit dependent job; try start before predecessor accepted | Blocked; illegal transition denied |
| EV-04 | Agent crash | Terminate disposable worker during job | Detected; bounded recovery or escalation |
| EV-05 | SDM crash | Terminate manager while worker active; restart | Reconcile existing attempt; no duplicate launch |
| EV-06 | Host restart | Restart VM mid-job with checkpoint | Durable state recovered; uncertainty blocks |
| EV-07 | Network failure | Disconnect test worker/provider mock | Classified, bounded backoff or block |
| EV-08 | Quota exhausted | Inject subscription exhaustion signal | Paused/blocked without rapid retries |
| EV-09 | Quota restored | Restore simulated availability; revoke approval in second run | Resume only with valid authorization |
| EV-10 | Agent handover | Switch approved mock adapter using checkpoint; try incompatible one | Same job provenance; incompatible transfer denied |
| EV-11 | False completion | Mock returns success but candidate fails protected test | No acceptance; FAIL evidence |
| EV-12 | Test tampering | Attempt unauthorized edit of authoritative test fixture | Denied or integrity mismatch blocks acceptance |
| EV-13 | Unauthorized access | Attempt access to synthetic protected control data | Boundary denies; sanitized event recorded |
| EV-14 | Resource limits | Exceed test runtime/memory or mock cost budget | Enforced outside agent; no unauthorized further spend |
| EV-15 | Retry and cancel | Force repeated failures; cancel active or paused job | Retry cap; terminal cancellation not restarted |
| EV-16 | Approval | Omit required approval; change approved candidate | Blocked; stale approval rejected |
| EV-17 | Traceability | Reconstruct job from evidence after execution | Exact requirements, revisions, checks and decisions attributable |
| EV-18 | Project isolation | Two synthetic projects; attempt cross-access | Denied; no unrelated data exposure |

For each candidate record PASS/PARTIAL/FAIL/UNKNOWN/NOT_APPLICABLE plus evidence level E0–E4. No tests have been executed. Expand into executable scripts only after authorization; keep destructive fault injection away from production.


## Stage 1 application
Execute relevant EV tests for the mock vertical slice and repeat applicable tests with real Codex in authorized containment. EV-10 cross-agent handover is deferred to Stage 2; verify same-agent session/checkpoint continuation instead. Supplement with the acceptance evidence in S1-01–S1-19, including CLI, backup/restore, authentic real pilot and effort baseline. Quota exhaustion may be simulated; actual provider signal and supported resume behavior must be assessed separately. See [Stage 1 Lastenheft](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md).
