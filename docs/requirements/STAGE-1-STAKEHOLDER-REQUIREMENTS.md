# Stage 1 stakeholder requirements — practical SDM (Lastenheft)

[Deutsch](STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md)

> Updated 2026-12-17. Strategic direction and Python 3/SQLite selected; detailed acceptance criteria and work orders require review. No blanket execution authorization.

## 1. Purpose and provenance

ASEI shall multiply our engineering capacity rather than become its largest consumer. Stage 1 must give a solo developer a practical, small Linux tool for continuing real Codex-assisted work without monitoring every process or manually restarting after every quota interruption. Stage 2 expands the infrastructure only after experience. This specification refines the [overall stakeholder requirements](STAKEHOLDER-REQUIREMENTS.md); it does not replace long-term goals.

The initial discussion established a deterministic Linux service, persistent queue, process supervision, quota-aware pause/resume, session references, checkpoints, independent tests and CLI. The uploaded filesystem-converter archive supports independent verification and recovery as general engineering principles but does not contain the full original SDM discussion. These requirements derive from the recovered earlier discussion and the owner’s current two-stage direction; operational details are new proposals.

## 2. Intended workflow

The owner registers a project, selects a small work package, defines its acceptance checks and authorizes execution. SDM stores it durably and dispatches Codex in a scoped workspace. The owner can disconnect the terminal. If quota is exhausted, SDM saves progress, marks the cause, waits for a supported eligibility signal or operator decision and safely resumes. After implementation it executes the approved independent checks, generates a report and leaves merge/release to the owner.

## 3. Boundaries

One local Linux control host; Codex is the only required real agent; one active job by default; local CLI; sequential jobs across explicitly registered projects. Test doubles may be used for targeted tests only; no standalone mock milestone. Real Codex from the first increment; UFC first practical project. Remote testing for fake-time later within Stage 1, not a first-use prerequisite. No GUI, distributed cluster, autonomous requirement decomposition, complex DAG engine, multi-provider handover, automatic merge/release, Windows/macOS runtime, PIMS integration or own language model is required. Do not defer core security, recovery or independent verification to Stage 2.

## 4. Functional and operational requirements

S1 requirements define full Stage 1, not a gate requiring every feature before first use. Each increment has a scoped gate; applicable safety and verification requirements are mandatory before use. Explicitly record deferred requirements and residual risks. ST links refer to the general Lastenheft. Evidence examples are draft acceptance criteria, not results.

| ID | Parent | Requirement | Acceptance evidence |
| --- | --- | --- | --- |
| S1-01 | ST-01, ST-13 | Register an explicitly approved local Git project and submit a bounded job with objective, prompt or requirement reference, base revision, allowed scope and acceptance checks. No autonomous planning. | Submit a valid job and reject missing project, criteria or authority. |
| S1-02 | ST-01, ST-02 | Persist the queue, job specification and each attempt before execution; retain state independently of terminal and login session. | Close CLI and restart service; queue and identities survive. |
| S1-03 | ST-01, ST-10 | Run on one Linux host, with one active development job by default and a deterministic scheduler; select only ready authorized jobs. Multiple registered projects may be served sequentially. | Queue jobs from two projects; no unintended parallel execution or cross-project writes. |
| S1-04 | ST-07 | Run real Codex through a supported noninteractive interface with explicit workspace, permissions and job identity; separate the adapter contract from the control logic. Test doubles are fixtures only; generic executor has no Codex dependency. | A real authorized Codex job produces an identified candidate; mock exercises failures. |
| S1-05 | ST-01, ST-09 | Observe actual process identity, start/exit, structured events, last progress and timeout; distinguish execution failure from verification failure. Detect stalls without treating mere silence as proof of failure. | Simulate exit, malformed event and bounded hang; observe correct states. |
| S1-06 | ST-03, ST-06 | Classify supported rate-limit, subscription-quota, cost-budget, authentication, network and unknown failures separately; never infer exact quota or reset from undocumented signals. | Inject each failure; correct class, conservative handling and clear explanation. |
| S1-07 | ST-06, ST-03 | On quota exhaustion retain workspace and progress, stop new affected dispatches, enter WAITING_FOR_QUOTA or blocked equivalent. Store supported reset/retry time and its provenance, or explicit unknown. No rapid probing, account switching or quota bypass. | Mock quota exhaustion; no further affected calls until authorized eligibility; unknown time visible. |
| S1-08 | ST-02, ST-06, ST-09 | Resume automatically only if supported availability evidence, policy, budget and job revision remain valid; otherwise offer explicit operator resume. Same Codex session reference may be reused if supported; otherwise resume from verified external context, never claim exact internal continuation. | Known reset/availability and revoked approval cases; unknown reset waits for operator. Preserve same job ID. |
| S1-09 | ST-02, ST-05 | Save checkpoints with job/attempt, Git base and candidate or captured diff, workspace, supported session reference, last observed state, outstanding work, criteria and diagnostics. Validate completeness and retain previous good checkpoint. Do not commit partial changes to main. | Interrupt mid-edit, restore last valid checkpoint or mark missing/unverified content; source branch intact. |
| S1-10 | ST-02 | Reconcile after agent, manager or host interruption: identify worker and candidate; avoid duplicate attempts and uncertain side effects. Preserve failed job evidence and block on ambiguity. | Agent/manager crash and host restart tests, including orphan worker; no duplicate launch. |
| S1-11 | ST-03, ST-10 | Apply external local runtime, CPU/memory/process/storage constraints appropriate to the chosen execution boundary; configurable retry cap and backoff. Record observed usage and unsupported limits; block execution if a mandatory boundary is unavailable. | Exceed disposable limits and retry cap; process tree controlled; no infinite loop. |
| S1-12 | ST-03, ST-08 | Use existing authorized Codex authentication only through supported mechanisms. Do not request or log secrets; no paid API fallback or spending escalation without explicit authorization. | Inspect logs/config and simulate auth or budget failure; no credential disclosure or fallback. |
| S1-13 | ST-08 | Use a separate job workspace and least-privilege execution boundary protecting host, other projects, manager state and acceptance tests. Worktree alone is not containment; restrict network and credentials to required scope. No root execution. | Negative access tests with synthetic files; deny control/test/other-project writes and unauthorized egress. |
| S1-14 | ST-04, ST-05 | Execute owner-selected build/test commands independently of Codex against an identified candidate under protected criteria and isolated test context. Capture exit status, configuration and output; zero agent exit is insufficient. | Mock declares success with failing test; reject. Passing candidate linked to exact revision/digest. |
| S1-15 | ST-04, ST-09 | Expose completed implementation, verification result and acceptance separately. Human reviews candidate and decides merge/release; no automatic main push, merge, publishing or policy/test weakening. Failed checks yield blocked/failed with bounded manually authorized correction. | Fail test, omit approval or change candidate after approval; no false COMPLETED or merge. |
| S1-16 | ST-09 | Provide a documented CLI for submit, list, status, quota, pause, resume, cancel, logs/reports and service status. Pause means no new work and safe interruption where supported, not a promise of instantaneous freeze. Cancel is terminal after worker disposition is recorded. | Operator can inspect and intervene without editing state database; cancelled job never auto-restarts. |
| S1-17 | ST-05, ST-09 | Generate a concise human-readable report and structured evidence for every job/attempt: timestamps, status, agent/version, revision, interruptions, usage if available, test results, open issues and next action; redact secrets. | Reconstruct one successful and one interrupted job from retained evidence. |
| S1-18 | ST-02, ST-10 | Document installation, start/stop, service restart, configuration, backup/restore and safe update on one Linux reference system. Durable data outside source checkout; recover from backup in test. Prefer existing Linux tooling. | Fresh install, restart and restore test on documented reference environment. |
| S1-19 | ST-11, ST-10 | Demonstrate practical value on a small low-risk UFC pilot after applicable scoped laboratory gates, not full Stage 1 acceptance. Record setup/maintenance effort, manual interventions, accepted tasks and interruptions recovered. Do not set arbitrary performance targets before baseline. | At least one real bounded pilot job independently checked and human reviewed; compare manual effort and document lessons. |

## 5. Lifecycle and user scenarios

Illustrative minimum states: QUEUED, RUNNING, WAITING_FOR_QUOTA, PAUSED, RECOVERY_REQUIRED, VERIFYING, AWAITING_APPROVAL, BLOCKED, FAILED, CANCELLED, COMPLETED. Map these to the existing conceptual state machine (QUEUED = CREATED/WAITING/READY as appropriate; TESTING = VERIFYING). WAITING_FOR_QUOTA is an explicit reason/state, not completion. An interruption is not automatically a failure; a successful process is not acceptance. Terminal states must not silently reopen. Explicit state/event semantics belong in the Stage 1 system specification.

Normal: submit → validate and queue → execute → verify → review → complete. Quota: run → checkpoint → wait → eligibility and authority check → reconcile → resume → verify. Crash: restart manager → reconcile actual process/workspace → resume/retry/block. Test failure: preserve candidate and evidence → report and block → owner approves bounded correction or closes job. Unknown provider signals require manual intervention; useful conservative operation is more important than speculative automation.

## 6. Non-functional priorities

Reliability, observable status, least privilege and low overhead are more important than throughput. Keep configuration small, defaults conservative and error messages actionable. Use existing Git, Linux service supervision and storage mechanisms where fit is demonstrated. Python 3 and SQLite selected. systemd and supported Codex CLI/SDK/app-server interfaces are design leads; exact choices remain open. Confirm availability and quota semantics with the installed version and permitted account; never scrape interactive UI or assume a reset time. No blind forced process termination as routine recovery.

## 7. Acceptance gates and work sequence

A. Focused reuse check: compare Symphony, Issue-Orchestrator and AgentFlow for the smallest relevant path, plus official Codex interface; evaluate Agentic SOP if a gap remains. Record what can be adopted/configured/reused; do not require exhaustive analysis of every candidate before a bounded implementation decision.

B. M01+M02 real vertical slice: generic executor and actual Codex, durable intent/outcome, bounded cancellation, verified containment, protected checks, documented install/remove. Use real harmless commands and targeted fault fixtures.

C. Early UFC pilot after applicable gates: bounded low-risk authorized real task, no real disk operations. Gather feedback and revise assumptions; do not wait for full Stage 1. No automatic resume until supported and verified; reconcile manually where needed.

D. Incremental completion: durable queue, quota/recovery, backup/restore and extended local verification; then remote fake-time target tests/profiles/matrix as applicable. Owner reviews full Stage 1 separately; Stage 2 from measured experience.

Mandatory evidence must be passed or formally respecified by owner; missing/unverified security controls cannot be waived merely to accelerate delivery. No implementation authorized by this requirements draft. See [evaluation catalog](../evaluation/TEST-CATALOG.md), [security concept](../security/SECURITY-CONCEPT.md), [SDM specifications](../components/sdm/README.md).

## 8. Open design questions for Pflichtenheft

Which supported Codex interface provides reliable events, session resumption and quota information? Which local isolation mechanism supports the required authentication without excessive privileges? Which SQLite schema, transaction and backup strategy ensures restart consistency? How will safe pause, cancelled-but-running processes and uncertain external side effects be represented? Which exact UFC repository/revision, low-risk task and acceptance fixture will serve as the pilot? What hard resource caps fit the actual Linux host? Resolve before the relevant implementation; do not expand Stage 1 to answer unrelated Stage 2 questions.

## 9. Additional requirements (stable IDs)
| ID | Parent | Requirement | Acceptance evidence |
| --- | --- | --- | --- |
| S1-20 | ST-07 | Generic process management and replaceable capability-aware agent contract; no provider logic in core. | Run ordinary command and real Codex via shared executor; inspect dependencies. Second real adapter later proves portability, not a Stage 1 prerequisite. |
| S1-21 | ST-08, ST-10 | Independent Python control runtime; explicit project identity/environment and effective versions. | Project PATH/link change cannot change control runtime; drift detected before resume. |
| S1-22 | ST-14 | First installable increment has ownership inventory, reversible installation and documented removal preserving projects/shared packages/data by default. | EV-19/20 disposable install/uninstall/reinstall; no shared resource lost. |
| S1-23 | ST-14, ST-02 | Consistent backup/restore and documented migration preserving evidence, preventing duplicate dispatch; automate later. | EV-21 restore test; documented manual cutover, exercise before claiming migration support; automation deferred. |
| S1-24 | ST-09, ST-13 | DR and human authority over goals/features/major changes; no self-update. | Blocking DR stops affected work; unrelated authorized work can continue. |
| S1-25 | ST-12, ST-04 | Later Stage 1 remote tests on separate configured Linux targets and CI evidence, not UFC first-use gate. | EV-23 fake-time target, digest/target/result binding, disconnect handled conservatively. |
| S1-26 | ST-11, ST-10 | Early real UFC feedback tests architecture and informs subsequent scope; no disposable product. | EV-24 first-use report with expected/actual effort, lessons, ADR/requirement changes. |

See [implementation brief](../strategy/IMPLEMENTATION-BRIEF.md), [development environments](../architecture/DEVELOPMENT-ENVIRONMENTS.md), [installation lifecycle](../operations/INSTALLATION-LIFECYCLE.md), [ADR-0004](../decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.md).
