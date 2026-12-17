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


## Additional controls
Control Python and environment explicit and protected from project startup/PATH; project account alone is not containment. Approve minimal execution mechanism for identity delegation, no unrestricted sudo or root service. Validate executable, argv, cwd, environment, process-tree limits and actual cancellation; cap/redact logs. Never grant agent access to database, install manifest, protected tests or verifier secrets. Adapter/provider selection is trusted configuration, not repository-supplied arbitrary program; data transfer and credentials scoped per provider. Remote targets: verify host identity, approved artifact, restricted user, no arbitrary privileged commands, no real disks in UFC pilot. Migration/uninstall: stop dispatch and reconcile, verify resource ownership, no symlink traversal, preserve projects and shared packages, protect consistent backups, no duplicate host ownership. Self-development requires separate candidate and human deployment. See [lifecycle](../operations/INSTALLATION-LIFECYCLE.md), [environments](../architecture/DEVELOPMENT-ENVIRONMENTS.md).


## Runtime identity and first-host gate (2026-12-17)

The runtime_identity module provides bounded, read-only file digest/ownership/mode observations. It rejects symlink path components, unexpected owners, unsafe write modes, hardlinks and observed file changes during hashing. It does not establish a complete execution identity or sandbox: actual ACLs, mount policy, file capabilities, dependencies, effective user rights and the check-to-use interval remain open. No dispatcher is connected. See [developer evidence](../components/sdm/FIRST-INCREMENT.md) and proposed [DR-0003](../decisions/DR-0003-REFERENCE-HOST-CONTAINMENT.md). All operational guards remain mandatory.
