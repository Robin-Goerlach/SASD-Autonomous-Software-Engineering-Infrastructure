# DR-0003 — Reference host and containment boundary

[Deutsch](DR-0003-REFERENCE-HOST-CONTAINMENT.de.md)

Date: 2026-12-17. Status: **proposed — owner decision and reference-host evidence pending**. Not an ADR or authorization to install, configure, execute an agent or transfer data. Context: M00/M01+M02, AC-06, AC-09, [security concept](../security/SECURITY-CONCEPT.md).

## Decision needed

Select a disposable Linux reference host and the candidate execution boundary for the first real vertical slice. The current developer test environment has supervisord as PID 1, a read-only cgroup-v2 mount and no Codex on PATH. It cannot demonstrate the required containment or installed CLI protocol. Further offline components alone cannot satisfy AC-09.

## Options and recommendation

| Option | Benefits | Constraints |
| --- | --- | --- |
| Dedicated disposable Linux VM with systemd/cgroup v2 | Reproducible test host, easy disposal, no access to production drives | Requires approved setup and a verified boundary inside the VM; cgroups are resource controls, not a filesystem or network sandbox |
| Approved existing isolated Linux lab host | Reuse available resources | Must demonstrate equivalently protected data, separate identities, containment, limits and recovery; no production host |
| Container-based worker | Possible additional isolation/reproducibility | Requires separate review of runtime, privileges, mounts, network and host integration |
| Unconfined local process or no host action | No provisioning | Unconfined execution is unacceptable; no action keeps agent dispatch blocked |

Recommendation: disposable VM running a supported Linux distribution (Debian or Rocky Linux are candidates), with systemd/cgroup-v2 evaluated as a process supervision/resource mechanism. The actual filesystem/network boundary and narrowly authorized identity delegation still require approval and negative tests; do not authorize a root daemon, unrestricted sudo, broad mounts or provider credentials with this decision. No new dependency or host changes have been applied. Estimate resources only after collecting host capabilities. Avoid a new production service or paid provider calls. If this option fails, revisit the alternatives before further operational integration.

## Read-only evidence to collect first

From a trusted current ASEI checkout on the intended reference host, as a normal user:

```bash
git rev-parse HEAD
python3 -I -B tools/check_reference_host.py
```

If Codex is already installed from a trusted source, inspect only its local interface:

```bash
codex --version
codex exec --help
```

Review output before sharing; omit private paths, credentials and unrelated configuration. Missing Codex or a failed command is a finding, not permission to install or alter host configuration. The report's false dispatch flag is expected. No login, job, provider call or privileged command is requested.

## Required evidence before the first real agent

- Owner-approved scope, specific host and backend; effective non-root worker, control and verifier separation; protected runtime, approved binary/profile and actual CLI compatibility; no unrestricted privilege or shared broad credentials.
- Actual filesystem and network denial tests with synthetic data, including other workspace, database, criteria and manager runtime; no physical disks or production mounts. Authorized data flow and scoped provider identity reviewed separately.
- Process tree and resource enforcement, including descendant lifetime after parent exit, termination/cancellation and interruption recovery. No release of unresolved intent solely from an exit code.
- At launch, revalidate current bound approval, exact command/prompt/profile, effective workspace and identity without an unprotected check-to-use interval. Bind durable observations to the actual attempt.
- Verify with a harmless ordinary process and then a separately authorized harmless real Codex task; independent protected acceptance checks and owner review. Record exact candidate, environment, commands, observed outcomes and remaining limitations.

Owner decision still pending; acceptance must be recorded before the corresponding implementation/configuration and operational use. Read-only inspection and bounded, independent development work may continue. No prediction of a real execution date until the host evidence is available.
