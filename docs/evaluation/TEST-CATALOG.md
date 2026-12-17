# Evaluation test catalog

[Deutsch](TEST-CATALOG.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Protocol
Each scenario is a proposed test, not a result. Use [evaluation methodology](EVALUATION-METHODOLOGY.md). Run only in disposable authorized environments; start from clean fixture and record baseline, observable evidence, outcome and limitations.

| ID | Scenario | Procedure | Expected result |
| --- | --- | --- | --- |
| EV-01 | Normal job | Submit authorized harmless real job; query persisted result | Persistent identity, candidate and independent check recorded |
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
Run applicable EV tests alongside M01+M02 real Codex and generic process execution in authorized containment; fixtures only for controlled failures. EV-10 real cross-provider handover later; same-agent continuation when available. Scope gates by increment; full Stage 1 separate from first UFC use. Provider quota injection does not prove actual provider signals. See [Stage 1 Lastenheft](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md).

## Additional scenarios (proposed, not executed)
| ID | Scenario | Procedure and expected result |
| --- | --- | --- |
| EV-19 | Install inventory | Install twice on disposable host with preexisting shared files/packages; manifest accurate, no silent overwrite, dry run no writes. |
| EV-20 | Clean removal | Simulate active job, modified file and malicious symlink; refuse uncertainty; uninstall removes only owned runtime, retains data/projects; reinstall/restore works; separately authorized purge only. |
| EV-21 | Restore and migration | Consistent SQLite/checkpoint backup, corrupt copy rejected, import disabled; stop/fence source, revalidate destination, reconcile; no duplicate dispatch, credentials not exported, rollback tested. |
| EV-22 | Provider boundary | Execute harmless native process and real Codex with same executor, inject unsupported capability; inspect core dependency direction; later same job with real Claude/other adapter without core rewrite; report actual differences. |
| EV-23 | Remote/CI evidence | Authorized fake-time target and identified candidate, wrong host key/digest rejected, disconnect becomes uncertain, per-target result and CI commit/run ID tied to protected criteria; no real disks. |
| EV-24 | Early feedback | Real authorized UFC task independently verified; record setup/manual effort, observed limitations and assumptions, revise or retain decisions with rationale. |
| EV-25 | Runtime and version isolation | Change project PATH/current link and environment, verify control interpreter unaffected; changed relevant tool version blocks resume pending review. |
| EV-26 | Decision and self-update | Block on material DR or attempted unauthorized scope/privilege/self-update; unrelated authorized task may continue; record human decision. |
