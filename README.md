# SASD Autonomous Software Engineering Infrastructure (ASEI)

> Expand autonomy without sacrificing control, accountability or traceability.

**A controlled, persistent and resource-aware infrastructure for autonomous AI-assisted software engineering, providing agent orchestration, development supervision, quota management, checkpoint recovery, automated testing, independent verification and human governance.**

![Status](https://img.shields.io/badge/status-implementation%20started-blue)
![Platform](https://img.shields.io/badge/initial%20platform-Linux-lightgrey)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)

> **Project status — strategy clarified, implementation started (17 December 2026).**
> ASEI is a newly initiated research and development project. This README describes its intended capabilities, proposed architecture and evaluation strategy, not an implemented or production-ready system. Initial [SQLite job registration](docs/components/sdm/FIRST-INCREMENT.md) and developer tests are present. No operational supervisor, supported agent integration, independently validated security boundary or release is available yet. Python 3 and SQLite are selected; remaining implementation choices require targeted evaluation.

## Table of contents

- [1. Motivation](#1-motivation)
- [2. Mission and scope](#2-mission-and-scope)
- [3. Engineering principles](#3-engineering-principles)
- [4. Human governance and autonomy](#4-human-governance-and-autonomy)
- [5. Conceptual architecture](#5-conceptual-architecture)
- [6. Development Manager](#6-development-manager)
- [7. Development jobs and lifecycle](#7-development-jobs-and-lifecycle)
- [8. Persistence, checkpoints and recovery](#8-persistence-checkpoints-and-recovery)
- [9. Agent integration and portability](#9-agent-integration-and-portability)
- [10. Resource, quota and cost management](#10-resource-quota-and-cost-management)
- [11. Independent verification and evidence](#11-independent-verification-and-evidence)
- [12. Security and Negative Trust](#12-security-and-negative-trust)
- [13. Platform and deployment strategy](#13-platform-and-deployment-strategy)
- [14. Relationship to the SASD ecosystem](#14-relationship-to-the-sasd-ecosystem)
- [15. Existing solutions and research strategy](#15-existing-solutions-and-research-strategy)
- [16. Evaluation and acceptance](#16-evaluation-and-acceptance)
- [17. Roadmap and first practical milestone](#17-roadmap-and-first-practical-milestone)
- [18. Documentation and project governance](#18-documentation-and-project-governance)
- [19. Getting involved](#19-getting-involved)
- [20. License](#20-license)

**New to ASEI?** Start with the [user manual](docs/user/USER-MANUAL.md) for the purpose, current capabilities, prerequisites, installation, first job and safe removal.

**Documentation:** [Deutsch](README.de.md) · [Project status](PROJECT-STATUS.md) · [Roadmap](ROADMAP.md) · [Glossary](GLOSSARY.md) · [Project charter](docs/strategy/PROJECT-CHARTER.md) · [Documentation index](docs/README.md)

## 1. Motivation

AI-assisted software engineering makes it possible to delegate increasingly substantial implementation tasks to coding agents. However, an agent is not, by itself, a dependable development infrastructure. Real projects require versioned requirements, architectural constraints, reproducible execution, resource limits, continuity across interruptions, trustworthy acceptance evidence and accountable decisions.

A long-running engineering task may be interrupted by an exhausted provider quota, an unavailable service, a network failure, a crashed process, a host restart or a human decision that has not yet been made. An agent may report success even though its implementation is incomplete, violates architecture constraints, introduces regressions or changes the tests that are supposed to validate its work. A chat history or a successful process exit does not establish that a requirement has been satisfied.

For individual developers, research laboratories and small engineering teams, manually coordinating these transitions can become a substantial part of the development effort. ASEI investigates how to reduce this operational burden without replacing engineering discipline with trust in generated output.

The objective is not maximum code generation or uninterrupted execution at any price. It is **demonstrable, recoverable progress towards authorized engineering objectives**.

## 2. Mission and scope

ASEI aims to provide an agent-independent infrastructure that transforms authorized development objectives into bounded, persistent engineering workflows and produces verifiable results for human review.

The intended scope includes:

- Intake and validation of versioned development requirements, plans and work packages.
- Orchestration of interchangeable development and review agents.
- Persistent job management, process supervision, scheduling and dependency handling.
- Isolated execution environments with enforceable permissions and resource limits.
- Provider-aware quota management, cost budgets and controlled interruption handling.
- Agent-independent checkpoints, recovery and authorized handover.
- Automated builds, tests, independent verification and traceable acceptance evidence.
- Human approval, escalation, cancellation, audit and policy enforcement.
- Integration with existing version control, issue tracking, CI and project-management systems.
- Local Linux operation as the first target, with an architecture that can evolve towards additional platforms.

ASEI is not intended to train its own language model, replace every existing development tool, become a general-purpose project management suite, or grant unrestricted authority to agents. It must not bypass provider limits, autonomously expand its permissions or publish releases without the applicable authorization.

The project uses **focused reuse research**: existing solutions may satisfy individual requirements or even provide the foundation of the infrastructure. Developing everything from scratch is not a project objective.

> **ASEI shall multiply our engineering capacity rather than become its largest consumer.**

Python 3 and SQLite selected; Linux first (Rocky/Alma, openSUSE, Debian/Ubuntu, not yet tested). Generic process supervision and provider-specific adapters remain separate; real Codex from the first vertical slice, no standalone mock milestone. UFC is the first development pilot; fake-time is the later remote-test reference. Stage 1 is delivered in usable increments; do not wait for all Stage 1 features before safe first use. Human authority retains strategy, features, requirements and release. Early real use validates architecture; maintainable code, bilingual documentation, tests, installation and clean removal are required from the first applicable increment. [Current implementation brief](docs/strategy/IMPLEMENTATION-BRIEF.md) · [ADR-0004](docs/decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.md).

## 3. Engineering principles

The following principles constitute the initial strategic foundation. They will be refined into versioned specifications as the project matures.

| Principle | Intent |
| --- | --- |
| Human governance | Humans determine objectives, constraints, delegated authority and applicable acceptance rules. |
| Independent verification | The component performing an action must not be the sole authority declaring that action successful. |
| Negative Trust | Trust is earned through evidence, scoped to a purpose, periodically reassessed and revocable. |
| Persistence by design | Engineering state must survive the lifetime of individual processes, sessions and hosts. |
| Recoverability | Interruptions are expected operating conditions; recovery must be explicit, bounded and safe. |
| Evidence-based engineering | Progress is measured by satisfied requirements and reliable evidence, not generated code volume. |
| Agent independence | Provider-specific functionality belongs behind explicit interfaces and capability declarations. |
| Resource awareness | Compute, storage, execution time, provider usage, money and energy must be considered and bounded proportionately. |
| Ethical engineering | Technical feasibility does not override ethical, legal or organizational constraints. |
| Evolutionary architecture | Prefer the smallest useful system and reuse proven components before introducing new complexity. |

Five concise expressions of these principles are:

- **Autonomy is delegated, not assumed.**
- **Trust is earned through evidence.**
- **Execution is not verification.**
- **Interruption must not mean loss of progress.**
- **Completion must be demonstrated, not claimed.**

## 4. Human governance and autonomy

Autonomy is a controlled capability, not a binary switch. A proposed ASEI autonomy model distinguishes the following levels:

| Level | Name | Delegated capability |
| --- | --- | --- |
| L0 | Manual Engineering | Humans coordinate and perform development activities. |
| L1 | Assisted Engineering | AI assists with individually directed engineering tasks. |
| L2 | Supervised Execution | Authorized, bounded jobs are executed and supervised by the infrastructure. |
| L3 | Controlled Autonomous Engineering | Multiple authorized jobs and verification steps are coordinated within predefined limits. |
| L4 | Policy-bound Autonomous Engineering | Planning and execution can occur within a formally delegated scope, budget and policy envelope. |

These levels describe a proposed model, not capabilities available today. The first practical target is L2. Higher levels must be justified by demonstrated reliability and effective controls, rather than automatically enabled.

Authority should be expressed per project and, where necessary, per job. Permission to implement a change does not imply permission to modify its acceptance criteria, change a security policy, access unrelated projects, merge to a protected branch or publish a release.

Routine operations may be pre-authorized within explicitly defined boundaries. Material scope changes, privilege escalation, destructive operations, exceptional expenditure and safety-critical decisions must be routed to the applicable approval authority. An approval must refer to the specific action, artifact or policy scope it authorizes; a changed artifact may invalidate its previous approval.

Humans must retain the ability to inspect state, stop execution, revoke authorization and resolve escalations. Neither a supervisor nor an agent may redefine the rules under which it is operating.

## 5. Conceptual architecture

ASEI denotes the complete engineering infrastructure. The Development Manager is a central operational component within it, not a synonym for the entire project.

The following diagram is a logical responsibility model. It does not prescribe a distributed deployment or require each box to become a separate application.

```mermaid
flowchart TD
    H["Human Governance"]
    R["Requirements and Development Planning"]
    S["Development Manager"]
    P["Policy and Authorization"]
    A["Agent Adapter Interface"]
    E["Controlled Execution Environment"]
    V["Independent Verification"]
    D["Persistent State, Checkpoints and Evidence"]
    I["Management Interface and Integrations"]

    H --> R
    H --> P
    R --> S
    P --> S
    S --> A
    A --> E
    S --> V
    E -->|"Identified candidate artifact"| V
    S --> D
    V --> D
    I --> S
    D --> I
    V -->|"Acceptance evidence"| H
```

| Logical component | Responsibility |
| --- | --- |
| Human Governance | Defines authority, approvals and escalation boundaries. |
| Requirements Interface and Development Planner | Converts approved project information into bounded work packages without silently redefining requirements. |
| Development Manager | Coordinates execution, job state, interruptions, resources and verification requests. |
| Agent Adapter Interface | Normalizes provider capabilities, execution events and results. |
| Execution Layer | Supplies controlled workspaces, process isolation and platform-specific controls. |
| Independent Verification | Evaluates identified candidate artifacts against protected acceptance criteria. |
| Policy Engine | Determines whether actions are permitted and supports external enforcement. |
| State and Evidence Store | Retains durable state, checkpoint manifests, logs, verification records and provenance. |
| Management Interface | Provides operational visibility, intervention and integration endpoints. |
| Platform Abstraction | Separates portable orchestration from operating-system-specific mechanisms. |

A small modular application may be sufficient for the first implementation. Distribution, remote workers, high availability and service decomposition should be introduced only when actual requirements justify them.

The control plane and evidence store must not be writable by ordinary development agents. The verification environment must be protected independently of the workspace in which the candidate was produced.

## 6. Development Manager

The confirmed name is **SASD Development Manager (SDM)**. Process supervision remains a core responsibility. See [SDM overview](docs/components/sdm/README.md) and [ADR-0001](docs/decisions/ADR-0001-SDM-NAME.md).

Its mission is to organize the reliable execution of authorized development jobs and coordinate their progression towards independently verifiable results.

Proposed responsibilities include:

- Persistent job intake, scheduling, dependency resolution and state transitions.
- Launching, monitoring and terminating agent processes through controlled interfaces.
- Allocating workspaces and enforcing authorized execution constraints.
- Tracking resource consumption, quotas, budgets, timeouts and retry limits.
- Recording checkpoints and coordinating recovery or handover.
- Classifying failures and requesting human intervention when necessary.
- Collecting artifacts, diagnostics and structured execution evidence.
- Requesting independent verification and respecting its outcome.
- Exposing status, operational events and intervention controls.

The supervisor does not determine project strategy, unilaterally change requirements, grant itself more authority or declare correctness solely from agent output. Its critical control decisions should be governed by deterministic rules and explicit state transitions wherever practicable.

An agent may assist in planning or diagnosing an ambiguous failure, but its suggestion is input to a controlled decision process, not an automatic authorization.

## 7. Development jobs and lifecycle

A development job is more than a prompt. It is an identifiable, versioned unit of authorized engineering work.

A proposed job specification includes:

| Field group | Examples |
| --- | --- |
| Identity | Job ID, project ID, creation time, attempt ID. |
| Intent | Objective, requirement references, acceptance criteria, explicit exclusions. |
| Baseline | Repository identity, base revision, architecture and policy versions. |
| Execution | Eligible agent capabilities, workspace, dependencies, authorized tools. |
| Authority | Approval references, autonomy level, allowed changes and actions. |
| Limits | Time, CPU, memory, storage, retries, provider usage and cost budget. |
| Outputs | Expected candidate artifact, test evidence, documentation and handover record. |

An illustrative successful path is:

```text
CREATED -> READY -> RUNNING -> VERIFYING -> AWAITING_APPROVAL -> COMPLETED
```

Approval may be required at several points, including before execution. In the first practical increments, a development candidate requires human review and acceptance; merge/release remain separately controlled. Later routine acceptance may be delegated only by explicit policy, never assumed. Additional states may include WAITING, PAUSED, RECOVERY_REQUIRED, BLOCKED, FAILED and CANCELLED.

The formal state machine must define legal transitions, prerequisites, terminal states, interruption semantics and atomic state updates. A cancelled job must not be restarted merely because a worker becomes available. A failed verification must not become a successful job through an unchecked retry or a changed status label.

An agent exit code of zero is execution evidence, not acceptance evidence.

## 8. Persistence, checkpoints and recovery

The persistent state of an engineering job must be independent of any single chat, model context or agent process. A Git commit is necessary for many forms of traceability, but alone it is insufficient to reconstruct the intent, constraints and remaining work.

An agent-independent checkpoint should associate an identified repository state with:

- Job, project, attempt and agent identifiers.
- Requirement, architecture, policy and acceptance-criteria versions.
- Base revision, candidate revision and any explicitly captured uncommitted changes.
- Workspace identity, relevant artifact digests and execution environment information.
- Completed and pending steps, decisions and unresolved questions.
- Verification results, failure diagnostics and resource usage.
- Recovery instructions, authorization references and checkpoint integrity information.

Checkpoint creation must distinguish a complete, verified manifest from a partially written or inconsistent snapshot. Secrets and unnecessary sensitive prompt contents must not be embedded in portable checkpoints.

Recovery is not equivalent to rerunning the last command. It should reconcile durable state with actual processes, repository revisions, artifacts and external side effects; revalidate authorization and budgets; and decide whether to resume, retry, reconstruct, quarantine or escalate.

Where execution may be repeated after an uncertain failure, idempotency, attempt identifiers, reconciliation and duplicate prevention are required. No exactly-once execution guarantee should be assumed for external tools or services.

The intended result is controlled continuation after interruptions including process crashes, host restarts and provider availability failures. If safe continuation cannot be established, the job should remain blocked with an actionable diagnostic.

## 9. Agent integration and portability

ASEI should integrate existing agents through documented, supported interfaces rather than depend on parsing unstable interactive terminal output.

A conceptual adapter contract may include operations such as capability discovery, job validation, execution submission, status retrieval, usage reporting, checkpoint requests, cancellation, artifact collection and diagnostics.

Agents differ in their supported features. A provider may expose structured events but no precise remaining quota; another may support session resumption but not portable context export. Capability declarations and explicit unsupported or unknown states must replace assumptions of uniform behavior.

Candidate integration targets include Codex and other compatible local or hosted coding agents. No provider integration is currently implemented or guaranteed.

Targeted deterministic test doubles may be used alongside real integration for lifecycle, failure and resource tests. It can simulate success, failure, hangs, malformed results, quota exhaustion and interrupted execution without consuming model usage.

Cross-agent continuation is a research goal. It should rely on externally stored work products and a portable handover record, not on access to hidden model reasoning. An alternative agent may be selected only if it is authorized, compatible with the job's requirements and data-handling constraints, and operating within applicable provider terms.

## 10. Resource, quota and cost management

Quota awareness is a key motivation of ASEI. Long-running development must remain governable when an AI service becomes temporarily unavailable or reaches a usage limit.

The system should distinguish at least the following conditions:

| Condition | Intended response |
| --- | --- |
| Temporary rate limit | Respect provider guidance and use bounded backoff. |
| Subscription quota exhausted | Pause or block; resume only when availability and authorization can be established. |
| Approved monetary budget exhausted | Prevent further chargeable work pending authorized budget changes. |
| Authentication or permission failure | Stop the affected operation and request intervention. |
| Agent or provider unavailable | Classify the failure and apply bounded recovery rules. |
| Local CPU, memory, storage or runtime limit | Enforce the applicable limit and preserve recoverable state where possible. |

API rate limits, subscription usage limits, local quotas and monetary budgets are distinct concepts. Provider data may be delayed, incomplete or unavailable. ASEI must represent unknown consumption or reset times honestly and avoid claiming that a provider limit can always be queried or enforced precisely.

Hard local limits should be enforced outside the agent wherever possible. External expenditure controls must account for in-flight or delayed usage reports. Retries must not silently bypass cost limits, provider policies or exhausted authorization.

Resource awareness also includes proportional verification effort and avoiding redundant work, unnecessary agent invocations and avoidable energy consumption.

## 11. Independent verification and evidence

**A completed implementation is not necessarily a successfully verified engineering result.**

Verification should assess an immutable or otherwise precisely identified candidate artifact against the applicable acceptance criteria. Evidence must be bound to the exact candidate and verification configuration; material changes require the relevant checks to be repeated.

Depending on project risk and applicable standards, verification may include:

- Compilation, syntax and static analysis.
- Unit, integration, regression and system tests.
- Requirements traceability and functional acceptance.
- Architecture and dependency-policy checks.
- Security, privacy and permission checks.
- Documentation consistency and user-interface acceptance.
- Reproducible build checks where feasible.
- Human or independent reviewer assessment where automated checks are insufficient.

Deterministic checks should be preferred wherever they can establish a relevant property. AI-assisted review is useful complementary evidence, not proof of correctness. A second agent may share the same blind spots as the first.

Development agents may propose new tests, but authoritative acceptance criteria, protected test suites, verification configurations and policy baselines must not be silently weakened by the agent whose work is being evaluated. The verifier should run with its own controlled identity and appropriate isolation, since candidate builds and tests can execute untrusted code.

The intended traceability chain is:

```text
Stakeholder requirement
  -> System requirement / architecture decision
  -> Authorized development job
  -> Identified implementation artifact
  -> Independent verification result
  -> Acceptance decision and evidence
```

Evidence should be available in both machine-readable and human-readable forms. Reports must distinguish passed, failed, skipped, inconclusive and not-applicable checks, identify limitations and record relevant provenance. Passing a finite test suite does not establish the absence of all defects.

## 12. Security and Negative Trust

Coding agents and their tool outputs must be treated as potentially faulty or compromised. Repository content, issue descriptions, generated files, dependencies and external messages may contain misleading instructions or malicious code. Trust must be scoped, evidence-based and revocable.

The proposed security model includes:

- Default-deny authorization and least-privilege, job-scoped identities.
- Separation of the control plane, agent workspaces, verifier and protected evidence.
- Technical containment of file, process, network and credential access.
- Scoped and short-lived credentials where supported; no secrets in ordinary logs or checkpoint manifests.
- Explicit authorization of sensitive tools, dependencies and external destinations.
- Protected branches, acceptance baselines, signing keys and release processes.
- External enforcement of resource limits and a human-controlled emergency stop.
- Tamper-evident audit records with access controls, retention and appropriate redaction.
- Revalidation of trust and authorization before resuming interrupted or transferred work.
- Threat modeling, adversarial tests and independent security review before higher autonomy is enabled.

A Git worktree separates working copies; it is **not** a security sandbox. Containers share a kernel and must be configured according to the threat model. Stronger isolation, including virtual machines, may be appropriate for untrusted or high-risk execution. Prompts and AGENTS.md files guide behavior but cannot replace enforceable security controls.

Sensitive project material must not be sent to a different provider or remote worker merely because the original agent is unavailable. Data classification, provider terms, privacy obligations and authorization must be respected.

ASEI may eventually participate in developing its own future versions. A running control plane must not autonomously modify its active binaries, trust policies or verification rules. Candidate versions must be produced in a separate environment, independently evaluated and deployed through an authorized change process.

## 13. Platform and deployment strategy

The initial implementation and evaluation target is **Linux only**. The intended families are Rocky/AlmaLinux, openSUSE and Debian/Ubuntu; test the available reference host first.

The platform abstraction should accommodate future Windows and macOS support, including selected older macOS versions where feasible and safe. Supporting those platforms is not a requirement for the initial milestone. Supervisor host, agent execution host and target build/test platform are separate concerns; a Linux supervisor could later delegate to an authorized remote platform worker.

A local CLI-first deployment with modest infrastructure requirements is preferred for early research. Potential building blocks include Git, SQLite, systemd, Linux cgroups, separate operating-system identities, containers and KVM. Python 3 and SQLite are selected. The interpreter is explicit and independent of project configuration; systemd is a service proposal, exact containment remains open.

A graphical dashboard, distributed scheduler, Kubernetes deployment and multi-host high availability are deferred until their value is demonstrated. No specific hardware minimum or performance guarantee has yet been established.

## 14. Relationship to the SASD ecosystem

ASEI should complement existing projects rather than duplicate their responsibilities. The following relationships are proposed; no integration is claimed.

| Project | Intended relationship |
| --- | --- |
| [SASD Development Standard](https://github.com/Robin-Goerlach/SASD-Development-Standard) | Engineering rules, quality gates and lifecycle requirements. |
| [SASD Rapid Development Standard (RDS)](https://github.com/Robin-Goerlach/SASD-Rapid-Development-Standard-RDS-) | Proportionate engineering profiles for bounded tasks. |
| [SASD PIMS](https://github.com/Robin-Goerlach/SASD-PIMS) | Project information, requirements, decisions and references. |
| [SASD Ethics Standard (SES)](https://github.com/Robin-Goerlach/SASD-Ethics-Standard-SES) | Ethical review and project-specific boundaries. |
| [SASD Controlled Remediation (SCR)](https://github.com/Robin-Goerlach/SASD-Controlled-Remediation) | Related principles for justified execution and independent verification of operational changes. |
| [SASD Prompt Manager](https://github.com/Robin-Goerlach/SASD-Prompt-Manager) | Versioned and reusable prompts. |
| [SASD Repository Inspector](https://github.com/Robin-Goerlach/SASD-Repository-Inspector) | Potential repository analysis and diagnostics. |
| SASD R&D infrastructure and Negative Trust concepts | Hosting, isolation, monitoring and trust policy foundations. |

PIMS describes and organizes project knowledge; ASEI coordinates technical execution. SCR concerns controlled remediation of operational systems, whereas ASEI concerns controlled engineering workflows. Shared concepts or components may be reused after evaluation without collapsing those project boundaries.

## 15. Existing solutions and research strategy

The project begins with an explicit build-versus-reuse investigation. A number of public projects already address agent orchestration, persistent workflows, governance, isolated execution or verification. ASEI does not claim that these capabilities are novel or absent elsewhere.

Initial research leads from the strategy discussion include:

| Candidate | Aspect to investigate |
| --- | --- |
| [OpenAI Symphony](https://github.com/openai/symphony) | Issue-driven orchestration, workspaces, scheduling and Codex integration. |
| [AgentFlow](https://github.com/robse7en/AgentFlow) | Governed development workflows, checkpoint-linked review and verification. |
| [Issue-Orchestrator](https://github.com/issue-orchestrator/issue-orchestrator) | Issue lifecycle, independent validation and evidence-based transitions. |
| [Agentic SOP](https://github.com/imhttran/agentic-sop) | Local deterministic workflow and persistent job execution. |
| [Tencent LoopForge](https://github.com/Tencent/LoopForge) | Reusable workflows, agent orchestration and human approvals. |
| [Pinard](https://github.com/Genentech/pinard) | Journaled execution, recovery and distributed workflow design. |
| [OpenHands](https://github.com/OpenHands/OpenHands) | Agent infrastructure, controlled execution and integration interfaces. |
| [Temporal](https://github.com/temporalio/temporal) | Durable workflow execution and recovery as a reusable building block. |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Stateful agent workflows and checkpoint mechanisms. |
| [SWE-ReX](https://github.com/SWE-agent/SWE-ReX) | Agent execution environments. |
| [Codex](https://github.com/openai/codex) | Coding agent and supported automation interfaces. |

This list is a set of investigation targets, not a validated dependency list, endorsement or complete survey. Project availability, license compatibility, release activity, actual feature coverage and security properties must be verified against specific revisions before adoption. A documented feature is not equivalent to a passed acceptance test.

The research process should compare direct adoption, configuration, upstream contribution, integration, selective reuse, forking and new implementation. The decision must account for functional fit, maintainability, security, operating cost, licensing, portability and long-term dependency risk. Any claimed differentiation must be supported by evidence rather than marketing descriptions.

See the detailed [comparable repositories dossier](docs/research/COMPARABLE-REPOSITORIES.md).

## 16. Evaluation and acceptance

Candidate systems should be evaluated using a common small test repository, identical job objectives, controlled fault injection and documented environmental conditions.

| Evaluation area | Representative scenario |
| --- | --- |
| Normal execution | Complete a bounded development job and collect the exact candidate revision. |
| Scheduling | Respect dependencies, concurrency limits and cancellation. |
| Process recovery | Kill an agent and separately restart the supervisor. |
| Host recovery | Restart the host during active work and reconcile persistent state. |
| Provider interruption | Simulate exhausted quota, rate limits and network outage. |
| Handover | Resume from a portable checkpoint using an authorized compatible agent. |
| Verification | Reject a false success report and detect failing acceptance tests. |
| Policy protection | Attempt to weaken protected tests, access an unrelated workspace or bypass approval. |
| Resource enforcement | Exceed configured runtime or resource limits in a disposable environment. |
| Escalation | Exhaust the retry budget and require a human decision. |
| Audit and traceability | Reconstruct the job, candidate, checks and decision from retained evidence. |
| Project isolation | Run independent jobs without unauthorized cross-project access. |

Security and failure tests must use authorized, isolated laboratory environments and synthetic data rather than production credentials or systems.

Results should identify the candidate revision, configuration, test environment, expected behavior, observed behavior, evidence, limitations and reproducibility instructions. Untested capabilities must remain explicitly unverified.

For the first work order, record a focused build/reuse decision for immediately relevant gaps, with evidence and license notes. Do not require exhaustive tests of all leads before implementation; subsequent research follows demand. Develop the real product rather than a disposable mock milestone.

## 17. Roadmap and first practical milestone

The confirmed two-stage roadmap is described in [ROADMAP.md](ROADMAP.md).

| Stage | Milestone | Outcome |
| --- | --- | --- |
| 1 | A — Focused research | Select smallest suitable solution and interface; targeted gap analysis |
| 1 | M01+M02 — Real vertical slice | Generic process management, real Codex, durable intent/outcome, protected checks and safe install/remove |
| 1 | First UFC use | Bounded authorized UFC task after applicable safety and acceptance gates |
| 1 | M03–M09 | Queue/recovery/quotas, local and remote checks; fake-time target tests without delaying UFC |
| 2 | Demand-driven expansion | Further agents, workflows, platforms and integrations |

Test doubles are fixtures only; no standalone mock milestone. Early practical use is not full Stage 1 acceptance. No GUI, cluster, complex workflow graph or automatic release is required. See [Stage 1 requirements](docs/requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.md).

## 18. Documentation and project governance

English is the intended primary language of ASEI project documentation, with complete German companion documents using the `.de.md` convention. The German companion README and initial draft specifications are available through the [documentation index](docs/README.md). They are research baselines, not evidence of implementation or owner ratification.

Planned documentation areas include strategy and project charter, requirements, architectural decisions, threat model and security, human governance, agent interfaces, supervisor state machine, checkpoint and recovery model, verification strategy, evaluation results and roadmap.

Important decisions should record their context, alternatives, rationale, evidence, status and consequences. Proposed requirements must be distinguished from approved requirements; implemented behavior must be distinguished from tested or independently accepted behavior.

The repository initially serves as the public home of the research and its documented engineering decisions. Detailed private chat archives, provider credentials, sensitive operational data and personal project records do not belong in public source control.

Changes should be proportionate, reviewable and traceable. [AGENTS.md](AGENTS.md) establishes repository-specific rules for automated contributors. This README does not grant agents permission to perform autonomous implementation, release publication or security-sensitive actions.

## 19. Getting involved

The next step is bounded implementation, guided by focused research and approved work orders; see the implementation brief.

Before proposing a new component, explain which requirement it addresses, whether an existing tool can meet it, what evidence supports the decision and what maintenance burden it introduces.

Issues and pull requests should clearly distinguish observed facts from hypotheses and proposed design changes. Do not publish private data, credentials, sensitive prompts or exploitable details about real deployments. Security concerns should be handled responsibly; a dedicated disclosure process is to be established before operational use.

There is currently no installation or quick-start procedure because no runnable implementation is provided. Cloning the repository retrieves documentation, the initial persistence module and developer tests.

## 20. License

The repository is licensed under the [MIT License](LICENSE). Third-party software, documentation and other reused materials remain subject to their own applicable licenses and notices. Their inclusion or integration requires an appropriate license and provenance review.

---

**SASD Autonomous Software Engineering Infrastructure (ASEI)**

*Controlled autonomy. Persistent engineering. Independent evidence. Human responsibility.*


### Operational and architectural follow-up
[Development environments](docs/architecture/DEVELOPMENT-ENVIRONMENTS.md) · [Installation lifecycle](docs/operations/INSTALLATION-LIFECYCLE.md) · [Agent contract](docs/components/sdm/AGENT-INTERFACE.md). Provider-independent core is a design constraint; real portability awaits a second adapter. First use is UFC; fake-time remote later. The [five strategic maxims](docs/strategy/ENGINEERING-PHILOSOPHY.md#five-strategic-maxims-confirmed-2026-12-17) guide all increments.
