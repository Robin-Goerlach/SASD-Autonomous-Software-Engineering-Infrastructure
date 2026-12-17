# Component boundaries

[Deutsch](COMPONENT-BOUNDARIES.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

| Component | Owns | Must not own |
| --- | --- | --- |
| Planning | Authorized work package proposal and dependency graph | Unilateral scope or policy changes |
| SDM | Job state, orchestration, execution coordination, recovery, escalation | Final acceptance or ethical override |
| Adapter | Agent-specific protocol and capability normalization | Authorization or unrestricted credentials |
| Executor | Workspace/process lifecycle and enforced limits | Job acceptance or policy editing |
| Policy | Authorization decisions and rationale | Unreviewed self-expansion |
| Verifier | Protected checks, result and evidence binding | Candidate implementation in same trust domain |
| Store | Durable records, provenance, access control | Autonomous engineering decisions |
| PIMS interface | References to approved project knowledge | Full duplicate project management |
| Management | Inspection and authorized intervention | Bypassing the control plane |

## Boundary review
For each new API identify owner, inputs, outputs, failure semantics, data classification and enforcement location. An operation that crosses a trust boundary needs authorization and evidence. Prefer direct modular interfaces at first; remote protocol design follows actual need. If reuse changes ownership, record the mapping and test the boundary rather than forcing identical internal components.


## Additional boundary rules
Generic executor: process start/observe/stop, environment, identity and external limits; no provider quota interpretation. Adapter: supported provider events, opaque session, usage/auth integration; no scheduler or policy ownership. Provisioning: system/package/toolchain setup and ownership inventory; not job execution. Lifecycle administration: consistent backup/import/removal, dispatch fencing; no project data deletion. Remote/CI verification: target identity and exact candidate results; not release authority. See [agent contract](../components/sdm/AGENT-INTERFACE.md), [environment](DEVELOPMENT-ENVIRONMENTS.md) and [lifecycle](../operations/INSTALLATION-LIFECYCLE.md).
