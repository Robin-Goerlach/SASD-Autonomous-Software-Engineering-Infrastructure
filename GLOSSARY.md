# Glossary

[Deutsch](GLOSSARY.de.md)

| Term | Meaning in ASEI |
| --- | --- |
| ASEI | SASD Autonomous Software Engineering Infrastructure, entire system |
| SDM | SASD Development Manager, confirmed operational component name |
| SDS | SASD Development Standard; historically Development Supervisor in early ASEI discussions |
| RDS | SASD Rapid Development Standard |
| Job | Versioned authorized unit of engineering work |
| Attempt | One identified execution of a job; not the job itself |
| Agent | Human or automated actor producing or reviewing work |
| Adapter | Capability-aware translation to a supported agent interface |
| Checkpoint | Identified artifact plus durable state, provenance and recovery context |
| Recovery | Reconciliation followed by authorized continuation, retry or escalation |
| Quota | Provider or local usage constraint; distinct from rate limit and cost budget |
| Rate limit | Constraint on usage per time window |
| Budget | Authorized expenditure or resource allowance |
| Evidence | Attributable observation tied to artifact, criteria and environment |
| Verification | Assessment against specified criteria, independent of production of result |
| Acceptance | Authorized decision that applicable criteria and approval requirements are met |
| Negative Trust | Scoped, earned, reassessed and revocable trust |
| Control plane | Protected orchestration, policy and state functions |
| Worktree | Separate Git working copy, not a sandbox |
| Sandbox | Enforced execution boundary; effectiveness depends on threat model |
| Idempotency | Repeat operation with intended effect no greater than one successful application |
| Reconciliation | Compare recorded and observed state, including external side effects |
| L2 | Supervised execution; first practical autonomy target |
| Phase 0 | Research and evaluation preceding a build-versus-reuse decision |
| Stage 1 | Practical Linux SDM with real Codex; test doubles only, real Codex first |
| Stage 2 | Experience-driven expansion |

## Additional terminology
- Decision Request (DR): blocking/nonblocking human decision proposal; accepted material decisions become ADRs.
- First usable increment: real bounded operational capability, not complete Stage 1.
- Provider adapter: replaceable capability-aware protocol implementation; not policy authority.
- Uninstall: remove owned runtime, retain data. Purge: separately authorized deletion of owned data.
- Control runtime: explicit ASEI Python independent of project environment.
