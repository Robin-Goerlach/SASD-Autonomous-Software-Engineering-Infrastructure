# Initial threat model

[Deutsch](THREAT-MODEL.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Assumptions
Agent, candidate code, repository text, issues and external tool results can be faulty or hostile. The host, privileged administrators, provider infrastructure and supply chain are separate trust assumptions; no architecture protects against every compromised root or kernel. Define acceptable residual risks before operation.

| ID | Threat | Candidate control | Test |
| --- | --- | --- | --- |
| T01 | Prompt injection in repository or issue | Treat content as data, enforce policy outside agent | EV-13 |
| T02 | False completion or test tampering | Protected criteria; independent candidate checks | EV-11, EV-12 |
| T03 | Cross-project access or secret exposure | Scoped identity, mounts, network and credentials | EV-13, EV-18 |
| T04 | Runaway processes or bills | External limits, budgets, bounded retries | EV-14, EV-15 |
| T05 | State corruption or duplicate execution after crash | Transactions, manifests, reconcile side effects | EV-04–06 |
| T06 | Stale approval or changed candidate | Version-bound authorization and revocation | EV-16 |
| T07 | Malicious dependency/build | Pin inputs where possible, isolate build, scan and review provenance | Verification plan |
| T08 | Audit deletion or manipulation | Protected append-oriented storage, integrity checks, backup | EV-17 |
| T09 | Agent modifies control plane | Separate identity and deployment path | EV-13 |
| T10 | Unauthorized transfer to another provider | Data classification and reauthorization | EV-10 |

## Review
Record attacker capabilities, assets, boundary, mitigations, evidence, likelihood/impact and residual risk. Test only authorized synthetic environments. Incident response: stop affected jobs, preserve sanitized evidence, revoke credentials, assess scope, restore from verified baseline and authorize restart. No live security testing is implied.

