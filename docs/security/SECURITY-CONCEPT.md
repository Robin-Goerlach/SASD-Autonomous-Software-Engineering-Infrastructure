# Security concept

[Deutsch](SECURITY-CONCEPT.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Protected assets and separation
Protect policy/approval records, credentials, source and customer data, job state, verification criteria, build artifacts and release credentials. Default deny. Separate control-plane identity, development identity and verifier identity; never share broad credentials. Worktrees are organizational separation only.

## Control requirements
- Authorize exact workspace, tools, network destinations and duration. Enforce outside model prompts.
- Use non-root execution, scoped credentials, minimal mounts, process/resource limits and an isolated network policy.
- Treat candidate builds and tests as untrusted execution. Verifier criteria and evidence storage are read-only to the agent.
- Store secrets outside logs and manifests. Redact and limit retention; protect evidence integrity and access.
- Bind checks and approvals to artifact/revision; revoke on material change.
- Deny unexpected privileges and unsupported security controls; fail closed for critical operations.
- Preserve emergency stop and independent incident review; no autonomous control-plane updates.

## Validation
Before real agents run, demonstrate denied cross-workspace access, denial of control-store writes, network restrictions, protected criteria, cancellation and limit enforcement in disposable environments. Record exact configuration and threat assumptions. Container/VM choice remains open; no validated boundary is claimed.

