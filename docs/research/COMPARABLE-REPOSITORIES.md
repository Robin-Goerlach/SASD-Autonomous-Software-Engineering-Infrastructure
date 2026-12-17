# Comparable repositories — research dossier

[Deutsch](COMPARABLE-REPOSITORIES.de.md)

> Documentation review on 2026-12-16 (E1). Public repository/documentation pages were located again; exact commit revisions, licenses and implemented behavior must be pinned and checked before adoption. No installation, code audit or practical test performed. Ideas and priorities are ASEI analysis, not demonstrated suitability.

## Purpose and selection

This dossier expands the [candidate inventory](STATE-OF-THE-ART.md). It covers all 16 investigation entries (Gas Town and Gas City separately, 17 repositories in total). Stage 1 needs a small locally usable Codex manager, not a replica of a large platform. Start with C01, C03, C02 and C16; examine C04 and C10 if gaps remain. Other candidates are targeted references or expansion options.

## C01 — OpenAI Symphony

**Repository:** https://github.com/openai/symphony

**Source:** https://github.com/openai/symphony/blob/main/SPEC.md

**Documented direction (E1):** A specification-driven issue orchestrator with an Elixir reference implementation. A tracker adapter normalizes work items, a scheduler claims eligible work, a workspace manager isolates working copies, and a Codex app-server runner streams status. Repository-owned WORKFLOW.md separates settings and prompt template; dispatch validation and retry/reconciliation are specified.

**Ideas for ASEI (hypothesis):** Study the specification before writing SDM's own scheduler: typed config, issue identity, workspace lifecycle, structured events and timeout distinctions. Prototype a local job source rather than assume a tracker is mandatory for ASEI.

**Open checks:** Does durable state survive a host restart independently of issue tracker/workspace? Which supported quota signal exists? Can independent acceptance and local resource controls be enforced without large extensions?

**Priority:** High / first study.

## C02 — AgentFlow (robse7en)

**Repository:** https://github.com/robse7en/AgentFlow

**Source:** https://github.com/robse7en/AgentFlow/blob/main/docs/installation.md

**Documented direction (E1):** A deterministic orchestration layer for requirements approval, coding and review using Claude Code, Codex and Copilot. It uses separate Git worktrees and a guided setup with Python, Node.js, Git and Zellij. The UI and terminal multiplexing add operational features beyond a minimal daemon.

**Ideas for ASEI (hypothesis):** Reuse the distinction between workflow controller and agent, checkpoint-linked review, explicit requirements approval and bounded rework. Investigate whether a minimal headless path is possible before adopting the whole application.

**Open checks:** Can an interrupted real Codex job resume after manager or host failure? Are criteria protected from agents? Does quota handling distinguish subscription from API budgets? Measure overhead and inspect session persistence.

**Priority:** High / first study.

## C03 — Issue-Orchestrator

**Repository:** https://github.com/issue-orchestrator/issue-orchestrator

**Source:** https://github.com/issue-orchestrator/issue-orchestrator/blob/main/README.md

**Documented direction (E1):** GitHub issue-centered control plane: eligible issues route to agent providers, per-issue worktrees isolate changes, and validation, review, bounded rework and human merge gates precede publication. The project explicitly treats agent completion as untrusted and checks the actual commit. GitHub labels and observed workspace state serve as external recovery truth.

**Ideas for ASEI (hypothesis):** Strong reference for independent completion and reconciliation. Map its gates to SYS-06/S1-14 and inspect artifact binding; consider adapting a local job backend if GitHub dependence is undesirable. Review the project quality contract rather than invent a new review process.

**Open checks:** Does it support required Codex subscription quota handling, session restart and local queue? Are worktrees accompanied by actual containment? Test failure of tracker/network without losing authorized work.

**Priority:** High / first study.

## C04 — Agentic SOP

**Repository:** https://github.com/imhttran/agentic-sop

**Source:** https://github.com/imhttran/agentic-sop/blob/main/docs/guides/PROJECT-SETUP.md

**Documented direction (E1):** An SDLC-oriented Go platform that routes work among models, plans and creates a task graph from a PRD, then coordinates implementation, verification and human approval. Its setup guide exposes initialization and planning as separate steps or as a combined run; the documented workflow is more comprehensive than Stage 1.

**Ideas for ASEI (hypothesis):** Study explicit phase boundaries, workflow state and acceptance gates. Check the persistence schema and whether a single bounded task can run without full SDLC automation; reuse a narrow module only if its contracts are suitable.

**Open checks:** Verify exact SQLite/state assumptions at a pinned revision, crash consistency, current Codex adapter capabilities, required model cost and isolation. Do not equate extensive documentation or commit count with reliability.

**Priority:** High / second focused study.

## C05 — Tencent LoopForge

**Repository:** https://github.com/Tencent/LoopForge

**Source:** https://github.com/Tencent/LoopForge/blob/main/docs/deployment.md

**Documented direction (E1):** Self-hosted software delivery platform combining coding-agent steps with scripts, reviewer roles, Docker sandboxes, human sign-off and reusable LOOP workflows. Documentation presents a broader team platform and GitHub delivery path; its access model and deployment assumptions need review.

**Ideas for ASEI (hypothesis):** Useful Stage 2 pattern for mixing deterministic tools and agents, workflow templates, fixed reviewers and evidence. Stage 1 might reuse a narrow executor or test convention, not necessarily its full platform.

**Open checks:** Review instance-wide data visibility, default network binding, sandbox assumptions, dependencies and measured RAM; verify checkpoint recovery and Codex quotas. Do not install on production or expose publicly for evaluation.

**Priority:** Medium / Stage 2 reference.

## C06 — Genentech Pinard

**Repository:** https://github.com/Genentech/pinard

**Source:** https://github.com/Genentech/pinard

**Documented direction (E1):** Go-oriented conductor/worker orchestration with durable messaging and persistent memory, turning issues into reviewed changes in GitLab or GitHub. Documentation describes control-host CLI/daemon, worker roles, NATS-related deployment and container images; source installation has multiple runtime dependencies.

**Ideas for ASEI (hypothesis):** Study durable event journals, worker identity, acknowledgment and recovery semantics; compare to a small SQLite journal. Separate state persistence from the necessity of a distributed broker.

**Open checks:** What happens to unacknowledged or partly performed steps after host failure? Are side effects reconciled, rather than blindly replayed? Can the architecture be reduced for a single host? Check exact quota and approval capabilities.

**Priority:** Medium / targeted recovery study.

## C07 — autoswe

**Repository:** https://github.com/autonomus-swe/autoswe

**Source:** https://github.com/autonomus-swe/autoswe

**Documented direction (E1):** Autonomous agent with API/worker separation, PostgreSQL and Redis, OpenAI-compatible endpoints and Docker execution. Its README describes non-root containers with dropped capabilities, read-only root, CPU/memory/process caps, narrow mounts and restricted network; Git actions are host-side tools.

**Ideas for ASEI (hypothesis):** Study the explicit sandbox contract, credential separation, typed tool interface, secret redaction and integration tests. These are candidate patterns for SDM execution isolation rather than reasons to replace Codex.

**Open checks:** Independently test documented containment against synthetic assets, storage/recovery and cost handling. Determine whether Codex CLI can fit the boundary with supported authentication; no claim it already does.

**Priority:** Medium / isolation reference.

## C08 — OpenHands

**Repository:** https://github.com/OpenHands/OpenHands

**Source:** https://github.com/OpenHands/OpenHands/blob/main/README.md

**Documented direction (E1):** Agent Canvas acts as a user-facing control center and selects local, remote or cloud backends. Its README lists OpenHands, Codex, Claude Code, Gemini and other compatible agents. Separate SDK/runtime repositories are potential integration surfaces.

**Ideas for ASEI (hypothesis):** Study capability discovery and backend abstraction; inspect software-agent-sdk and execution contracts. An existing interface may save effort later, particularly when adding heterogeneous agents or remote workers.

**Open checks:** Which component owns durable job state and actual sandbox policy? Does real Codex run with subscription quotas and controlled recovery? Verify licenses and minimal deployment requirements separately for each repository.

**Priority:** Medium / integration and Stage 2.

## C09 — Paperclip

**Repository:** https://github.com/paperclipai/paperclip

**Source:** https://github.com/paperclipai/paperclip/blob/master/docs/guides/board-operator/managing-agents.md

**Documented direction (E1):** Agent-management platform built around organizational tasks, periodic heartbeats, role assignment and budgets. The current agent-management documentation explicitly distinguishes dollar budgets from provider subscription usage recorded at zero dollars. This is directly relevant to avoiding false equivalence of spend and quota.

**Ideas for ASEI (hypothesis):** Study job wake-up, budget reservations, idle behavior and role-based approvals; borrow the explicit usage classification, not a whole simulated corporate hierarchy. Useful for Stage 2 governance.

**Open checks:** Test exhausted subscription independently of money budget, delayed usage, no-budget policy and concurrent wakeups. Independent software acceptance is a separate requirement not established by budget management.

**Priority:** Medium / budget reference.

## C10 — Agent Orchestrator

**Repository:** https://github.com/OrchestratorInc/agent-orchestrator

**Source:** https://github.com/OrchestratorInc/agent-orchestrator/blob/main/AGENTS.md

**Documented direction (E1):** A multi-agent delivery platform managing tasks, sessions and pull requests with desktop/mobile interfaces. The repository instructions describe a Go backend with CLI, loopback daemon, SQLite, lifecycle/reaper and runtime/workspace/agent/tracker adapters. Current backend differs from earlier versions; study pinned revision.

**Ideas for ASEI (hypothesis):** Particularly relevant daemon/CLI separation and worker reaping; compare the minimal headless backend to our Stage 1 needs. Reuse adapter boundaries and diagnostics concepts where fit is demonstrated.

**Open checks:** Can automatic merge be disabled and independent checks made mandatory? What state survives host restart, how are orphans handled, and which Codex quota signals are supported? Review licensing, no adoption based on stars.

**Priority:** High / reserve Stage 1 candidate.

## C11a — Gas Town

**Repository:** https://github.com/gastownhall/gastown

**Source:** https://github.com/gastownhall/gastown

**Documented direction (E1):** Multi-agent workspace manager using persistent task/worktree concepts, role-oriented coordination and telemetry. Its README describes Git-backed hooks and work that remains across agent restarts, along with convoy/task coordination and operational events.

**Ideas for ASEI (hypothesis):** Study separation of task records from live sessions, reusable workflow descriptions and structured lifecycle telemetry. Avoid adopting role complexity for a one-agent Stage 1 system.

**Open checks:** Verify state consistency across host restart and protected acceptance criteria, resource limits, credential scopes and exact required dependencies. Git worktree persistence is not proof of sandboxing or complete recovery.

**Priority:** Later / multi-agent.

## C11b — Gas City

**Repository:** https://github.com/gastownhall/gascity

**Source:** https://github.com/gastownhall/gascity

**Documented direction (E1):** Orchestration-builder SDK that executes formulas as graphs, records work in a versioned store, distributes ready tasks among agents and gates steps on dependencies and reviews. The README describes scheduled/event-driven orders and reusable packs, multiple runtimes and agents.

**Ideas for ASEI (hypothesis):** Useful Stage 2 reference for reusable workflow graphs, explicit dependencies and agent/runtime portability. Compare file-based versus richer task stores; do not require a DAG engine in Stage 1.

**Open checks:** Check actual resource footprint, crash semantics and separate verifier protection. Determine whether the dependency and runtime stack is proportionate to the target workload.

**Priority:** Later / workflow expansion.

## C12 — Multi-Agent Orchestrator (kevinkicho)

**Repository:** https://github.com/kevinkicho/multi-agent-orchestrator

**Source:** https://github.com/kevinkicho/multi-agent-orchestrator

**Documented direction (E1):** Coordinates OpenCode workers using an LLM-based planning and supervisory layer. Documentation exposes configurable stall thresholds, restart and cycle limits, provider configuration, dashboard and scoped worker GitHub access. Its model-based controller differs from ASEI's deterministic control preference.

**Ideas for ASEI (hypothesis):** Study bounded restart counters, liveness detection, scoped credentials and explicit configuration. Keep critical policy and state transitions deterministic; do not make a second LLM mandatory merely to supervise the first.

**Open checks:** Check cost of supervisory reasoning, persistence after crashes, compatibility with Codex, human approval and actual verification independence. Test whether a deterministic subset is reusable.

**Priority:** Later / supervision ideas.

## C13 — Temporal

**Repository:** https://github.com/temporalio/temporal

**Source:** https://github.com/temporalio/documentation/blob/main/docs/evaluate/understanding-temporal.mdx

**Documented direction (E1):** General durable workflow platform using persisted event history to reconstruct workflow execution. It provides workflow execution semantics, not a coding-agent-specific manager. Workflow determinism, activity retry and side-effect boundaries must be designed correctly.

**Ideas for ASEI (hypothesis):** Study event-history replay, timers, retry policies, idempotency and reconciliation. Consider adoption if complex durable scheduling exceeds a local queue; use the concepts even if no Temporal dependency is justified.

**Open checks:** Measure server/storage/worker overhead on the intended Linux host. Verify process side effects and cancellation semantics; durable workflow state does not guarantee exactly-once external actions.

**Priority:** Medium / durable execution building block.

## C14 — LangGraph

**Repository:** https://github.com/langchain-ai/langgraph

**Source:** https://github.com/langchain-ai/langgraph/blob/main/libs/checkpoint/README.md

**Documented direction (E1):** Graph-based agent workflow framework with checkpointers that persist graph state and facilitate interruptions and human-in-the-loop behavior. Checkpoint semantics operate at graph execution boundaries; this is not automatically persistence of arbitrary subprocess state.

**Ideas for ASEI (hypothesis):** Study graph checkpoints, interruption/approval modeling and state serialization for Stage 2. For Stage 1 compare a simple finite-state machine before introducing an agent framework.

**Open checks:** Check consistency of external Git/process effects, storage durability, security boundaries and required dependencies. Does framework add value without an internal LLM-driven workflow?

**Priority:** Later / workflow building block.

## C15 — SWE-ReX

**Repository:** https://github.com/SWE-agent/SWE-ReX

**Source:** https://github.com/SWE-agent/SWE-ReX

**Documented direction (E1):** Runtime interface for executing commands in local or cloud sandbox environments; a reusable execution substrate, rather than a full development lifecycle or governance platform.

**Ideas for ASEI (hypothesis):** Study executor API, lifecycle and portability; evaluate whether it reduces custom containment work. Keep SDM authorization, queue and verification independent of execution backend.

**Open checks:** Inspect exact backend threat model, local support, credential and network policy, timeout/cancellation and real Codex compatibility. Runtime abstraction alone is not proof of containment.

**Priority:** Medium / execution building block.

## C16 — OpenAI Codex

**Repository:** https://github.com/openai/codex

**Source:** https://developers.openai.com/codex/noninteractive/

**Documented direction (E1):** Terminal coding agent. Official noninteractive documentation describes codex exec for scripts/CI; app-server documentation describes structured integration for authentication, history, approvals and streamed events and recommends SDK for job automation. Codex is an execution target rather than a competing whole infrastructure.

**Ideas for ASEI (hypothesis):** Compare exec structured output and supported resume, SDK and app-server on the installed version. Start with the smallest supported interface meeting S1 requirements; use explicit sandbox and approval settings, collect events without parsing TUI.

**Open checks:** Test actual supported subscription quota/reset signals, session references and recovery; distinguish unknown from unavailable. Never bypass terms or silently fall back to billed API. App-server: https://developers.openai.com/codex/app-server/

**Priority:** Essential / immediate.

## Adoption decision and next steps

For each candidate, record license, commit, deployment model and supported interfaces first. Run the same small Git test job and critical Stage 1 scenarios: durable queue, real Codex, quota, controlled restart, no duplicate execution, external containment, independent test, report and human approval. Missing evidence stays unknown. Ideas are not code reuse; review license and provenance before copying code. Build only where a relevant gap and proportionate solution are demonstrated.

See [Stage 1 requirements](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md), [test catalog](../evaluation/TEST-CATALOG.md) and [gap analysis](GAP-ANALYSIS.md).

## Updated investigation scope (2026-12-17)
These profiles remain documentation-level leads; no new candidate evidence is claimed. For the first work order inspect only immediate relevant reuse opportunities and Codex interface; remaining scenarios later. Python 3/SQLite selected, generic executor and actual Codex from the first vertical slice. Provider-neutral boundaries are required; Claude Code is a future real validation candidate, not an already evaluated replacement. UFC real pilot precedes full Stage 1; fake-time remote later. See [implementation brief](../strategy/IMPLEMENTATION-BRIEF.md).
