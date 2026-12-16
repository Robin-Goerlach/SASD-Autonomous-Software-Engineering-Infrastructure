# Strategic roadmap

[Deutsch](ROADMAP.de.md)

Status: proposed milestones, not release dates or version numbers.

| Phase | Deliverable | Exit gate |
| --- | --- | --- |
| 0 Research | Charter, requirements, candidate inventory, reproducible evaluation, gap analysis | Owner approves reuse/build decision and justified next scope |
| 1 SDM foundation | Minimal persistent lifecycle, mock adapter, CLI and independent result check | Normal, cancellation and invalid-transition tests pass |
| 2 Resilience | Checkpoints, reconciliation, failure classes, bounded retries, isolation and local limits | Crash/restart and negative security tests pass |
| 3 Agent integration | Supported real adapter and quota-aware interruption handling | Authorized sandbox run with documented provider limits |
| 4 Verification/governance | Protected criteria, evidence, approval and audit | False completion rejected and required approval enforced |
| 5 Autonomous workflows | Dependencies, limited corrections, eligible agent handover | L3 delegation independently validated |
| 6 Expansion | Justified integrations, remote workers and platform adapters | Demand, threat model and acceptance established |

Phase 0 substeps: 0.1 documentation; 0.2 charter; 0.3 principles; 0.4 state of the art; 0.5 candidate inspection; 0.6 test protocol; 0.7 practical evaluation; 0.8 gap analysis; 0.9 decision. These labels are planning steps, not software versions.

Do not prioritize a GUI, Kubernetes, high availability, Windows/macOS implementations, self-modifying control plane, unrestricted planning or automatic releases ahead of the first proven workflow. Independent verification and security start with the first executable work, not only in their expansion phases. Revisit priorities at every gate.
