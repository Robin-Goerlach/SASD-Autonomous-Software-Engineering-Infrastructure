# ADR-0004: Incremental implementation, human governance and provider independence

[Deutsch](ADR-0004-INCREMENTAL-IMPLEMENTATION.de.md)

**Status:** Accepted strategic direction, 2026-12-17. This records the owner's decisions in the strategy discussion; detailed mechanisms and work-package approval remain separate. Refines ADR-0002 and ADR-0003, superseding their standalone mock milestone.

## Decision
Start developing the actual maintainable product in small usable increments. Python 3 and SQLite are selected for the initial SDM control plane. Linux is the initial runtime: Rocky/AlmaLinux, openSUSE, Debian/Ubuntu are intended families, not a claim of tested support. The control runtime is explicitly selected independently of project PATH and runtime versions. Generic process supervision is independent of the coding agent. Real Codex is the first adapter from the first vertical slice; no separate mock product or mock-only milestone. Use real harmless processes and targeted test doubles for faults; no quota consumption merely to test failure paths.

UFC (Universal Filesystem Converter) is the first real development reference. Do not wait for all of Stage 1 before a bounded, verified UFC job can run. SASD-fake-time is the reference for later separate Linux target tests; these must not block UFC. Remote tests and existing GitHub/GitLab CI complement, not replace, independent verification. No broad installation/toolchain manager or database server deployment is a prerequisite. Project accounts and toolchains are project-specific; provision only what is needed.

Human authority retains project selection, purpose, feature selection, requirements, priorities, ethical constraints, major architecture, spending, security policy and release. Delegated planning of approved work packages, execution, recovery and testing is permitted within recorded authority. No self-directed evolution, model training, expansion of authority or automatic installation of the manager's own modified code. ASEI may develop ASEI in a separate candidate workspace under the same rules.

Provider/model/agent independence is a design constraint from the first adapter, not a requirement to build several integrations now. Keep job state, evidence, generic process operations and policy outside provider sessions. A later real Claude Code adapter is the preferred example for validating portability; selection and supported capabilities must be configurable. Provider change requires explicit authorization and data-transfer policy; never treat provider sessions as portable or circumvent quotas.

## Rationale and consequences
Early real use tests architecture assumptions, reduces sunk cost and directs subsequent features. Maintain documentation (English and German), stable requirement IDs, traceability, tests and clear interfaces from the first increment. Replace a failed approach when evidence warrants it, but do not deliberately implement a throwaway product. Clean installation, backup, migration and removal are first-class lifecycle concerns; documented reversible removal from the first installable version. See [implementation brief](../strategy/IMPLEMENTATION-BRIEF.md), [lifecycle](../operations/INSTALLATION-LIFECYCLE.md), [environments](../architecture/DEVELOPMENT-ENVIRONMENTS.md), [agent contract](../components/sdm/AGENT-INTERFACE.md).

## Remaining decisions
Specific Python minimum and packaging, SQLite schema/transaction policy, Codex interface and authentication, execution boundary, service identity and supervision, hardware/resource caps, exact UFC job, remote transport and second adapter remain to be verified/approved as applicable. No implementation, release, spending, external host access or destructive operation authorized by this record alone. Reconsider using measured feedback; record significant changes as subsequent ADRs.
