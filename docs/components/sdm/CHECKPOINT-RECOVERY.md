# Checkpoint and recovery model

[Deutsch](CHECKPOINT-RECOVERY.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Manifest
A checkpoint includes job/spec revision, attempt, project and adapter identity; base and candidate Git revision; digest of explicitly captured dirty changes/artifacts; workspace/environment identity; requirements, architecture, criteria and policy refs; completed/pending work and open decisions; verification observations; usage; authority and recovery instructions. Git commit alone is insufficient. No credentials or hidden model reasoning.

## Persistence protocol
Write a staging manifest and referenced artifacts, validate completeness and integrity, then atomically publish a complete marker and update last-valid pointer. Retain prior valid checkpoint if any part fails. Exact transaction/fsync/backup strategy depends on selected storage. Validate restore in fault tests, not only successful writes.

## Reconciliation algorithm
1. Freeze dispatch for uncertain job; load last durable spec, attempts and checkpoint.
2. Observe actual worker identity, workspace revision, artifact integrity and external side effects.
3. Identify completed, incomplete and ambiguous effects; avoid duplicate execution.
4. Revalidate authorization, policy, limits, dependency state and adapter compatibility.
5. Choose safe continuation, bounded retry with new attempt, reconstruct, quarantine or escalate. Never resume revoked/cancelled work.
6. Record rationale and outcome; reverify affected candidate.

Classify crash, host restart, network, rate, quota, cost, permission, invalid result and storage corruption distinctly. Unknown side effects require operator decision. A handover to another adapter needs compatible artifacts, approved data transfer and independent validation. Recovery is an explicit operation, not a generic retry.


## Migration and environment continuity
SQLite selected: design consistent backup and checkpoint/artifact consistency, not live DB copy. Capture resolved environment/tool versions and attempt adapter identity, provider session separately; revalidate after PATH/current changes, host move or adapter change. Unknown session continuity cannot be claimed. Imported queue stays disabled until old owner stopped/fenced, artifacts verified, identities mapped, provider reauthenticated, authorization and external effects reconciled. Use [installation lifecycle](../../operations/INSTALLATION-LIFECYCLE.md). First bounded real use can rely on explicit manual reconciliation if automatic recovery not verified; never silently relaunch or claim full recovery.
