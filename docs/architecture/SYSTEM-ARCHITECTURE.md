# System architecture

[Deutsch](SYSTEM-ARCHITECTURE.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Logical boundaries
The control plane contains SDM, policy evaluation, scheduler and protected job/evidence access. The execution plane contains bounded development workspaces and adapters. Verification is a separate trust domain with protected criteria and read-only access to the exact candidate (builds run in disposable environments). Human management and project information systems are external actors with scoped interfaces.

```mermaid
flowchart LR
  H[Human authority] --> P[Policy]
  R[Requirements] --> M[SDM]
  P --> M
  M --> A[Agent adapter]
  A --> X[Isolated execution]
  X --> C[Candidate artifact]
  C --> V[Independent verifier]
  M --> S[State and evidence]
  V --> S
  V --> H
```

## Contracts
- Planning emits immutable job specifications; changes create new revisions.
- SDM requests execution with attempt ID and authorization reference; execution returns observations, not acceptance.
- The verifier consumes candidate digest, criteria revision and environment definition; emits structured signed or attributable evidence.
- The state store supports atomic transitions, version checks, attempt uniqueness and integrity-protected records.
- Policy decisions identify action, subject, resource, version, expiry and reason. Enforcement is outside the agent.
- Management exposes status and scoped interventions, not unrestricted shell access.

## Deployment alternatives
Evaluate local modular monolith, reuse of a workflow engine, and existing development orchestrator integration. Compare recovery guarantees, isolation, operator burden, portability and licensing. A separate service per logical component is not required. Begin with a local Linux evaluation, no production deployment.

## Failure boundaries
Crash of worker, SDM or host is distinct. Persist intent before side effects; observe and reconcile results before retry. Protect control and verifier from both agent and candidate code. Uncertainty blocks progress rather than fabricating success.


## Current deployment and dependency direction
Python 3/SQLite selected for the control plane. Generic process supervision is beneath SDM and adapter; provider protocol cannot leak into scheduler/store. Development, independent verification and remote/CI targets are separately scoped identities. Use explicit manager interpreter and per-project environment. One small modular Linux application initially, not a distributed service architecture. The first slice integrates actual Codex and ordinary process execution; targeted fixtures only. UFC first, fake-time remote tests subsequently. Reuse decisions remain focused.

```mermaid
flowchart TD
  H[Human authorization] --> M[SDM Python control]
  M --> D[(SQLite state)]
  M --> A[Agent contract]
  A --> C[Codex adapter]
  A -. later .-> Q[Other adapter]
  M --> E[Generic executor]
  C --> E
  Q --> E
  E --> W[Scoped project execution]
  M --> V[Independent verification]
  V --> T[Local or later remote target / CI]
  T --> D
```
Arrows to state are logical evidence ingestion, not direct worker write access. Keep migration, ownership and installation data separate from project data. See [development environments](DEVELOPMENT-ENVIRONMENTS.md), [lifecycle](../operations/INSTALLATION-LIFECYCLE.md) and [implementation brief](../strategy/IMPLEMENTATION-BRIEF.md).
