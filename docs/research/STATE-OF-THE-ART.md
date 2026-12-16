# State of the art and candidate inventory

[Deutsch](STATE-OF-THE-ART.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Research question
Can existing software satisfy ASEI's needs for persistent, resource-aware, controlled autonomous development, or is a new SDM implementation warranted? Search both direct orchestrators and general workflow, isolation and verification components. Do not equate feature lists with demonstrated behavior.

## Initial candidate leads
These URLs and study questions are carried forward from the strategy discussion. They are **not a fresh audit**; revisions, licenses, existence and capabilities must be checked before scoring. Record unavailable or renamed projects instead of inferring their status.

| ID | Candidate | Investigation focus |
| --- | --- | --- |
| C01 | [OpenAI Symphony](https://github.com/openai/symphony) | Issue-driven scheduling, workspaces, restart reconstruction, Codex integration; compare SPEC.md with code. |
| C02 | [AgentFlow](https://github.com/robse7en/AgentFlow) | Deterministic governance, review tied to checkpoints, resumption and budgets. |
| C03 | [Issue-Orchestrator](https://github.com/issue-orchestrator/issue-orchestrator) | Issue-driven state machine, independently checked completion, crash recovery. |
| C04 | [Agentic SOP](https://github.com/imhttran/agentic-sop) | Local state, deterministic scheduling and quality gates. |
| C05 | [LoopForge](https://github.com/Tencent/LoopForge) | Workflow composition, approvals, isolation and multiple agents. |
| C06 | [Pinard](https://github.com/Genentech/pinard) | Durable journal, distributed execution and restart semantics. |
| C07 | [autoswe](https://github.com/autonomus-swe/autoswe) | Isolation, limits and persistent agent state. |
| C08 | [OpenHands](https://github.com/OpenHands/OpenHands) | Agent SDK, environments and orchestration. |
| C09 | [Paperclip](https://github.com/paperclipai/paperclip) | Budgets, organizational governance and task continuity. |
| C10 | [Agent Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) | Parallel workspaces, pull requests, CI and review loops. |
| C11 | [Gas Town](https://github.com/gastownhall/gastown) / [Gas City](https://github.com/gastownhall/gascity) | Multi-agent teams, persistent tasks and workflow graphs. |
| C12 | [Multi-Agent Orchestrator](https://github.com/kevinkicho/multi-agent-orchestrator) | Supervisor, quota coordination and checkpoints. |
| C13 | [Temporal](https://github.com/temporalio/temporal) | Durable workflow execution, side-effect reconciliation. |
| C14 | [LangGraph](https://github.com/langchain-ai/langgraph) | Stateful graphs, persistence and interruption handling. |
| C15 | [SWE-ReX](https://github.com/SWE-agent/SWE-ReX) | Execution environment abstractions and containment assumptions. |
| C16 | [Codex](https://github.com/openai/codex) | Supported structured CLI/SDK/app-server integration and usage signals. |

Priority: C03, C02, C01, C04, C05; C06 specifically for recovery. C13–C16 are potential technical building blocks, not necessarily comparable complete platforms.

## Evidence workflow
For each candidate record canonical URL, checked date, commit/tag, license and obligations, architecture, dependencies, supported runtime, known limitations, source anchors, and test results. Distinguish documentation claims, code-inspected behavior and reproduced outcomes. Compare the same requirements and test scenarios; note version drift. Do not count stars as proof of maturity or absence of documentation as absence of a feature.

Use [methodology](../evaluation/EVALUATION-METHODOLOGY.md), [gap analysis](GAP-ANALYSIS.md) and [decision register](../decisions/README.md).


## Detailed profiles and Stage 1 focus
See [comparable repositories](COMPARABLE-REPOSITORIES.md). Prioritize C01, C03, C02 and C16 for the first bounded decision, then C04/C10 if necessary; other leads are targeted or Stage 2 research. All remain E1 or unverified until pinned source inspection and tests.
