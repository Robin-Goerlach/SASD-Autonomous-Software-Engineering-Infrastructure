# First implementation increment — job registration

[Deutsch](FIRST-INCREMENT.de.md)

Date: 2026-12-17. Partial M01 foundation; not M01+M02 acceptance, not installable or operational ASEI.

## Scope
The provider-independent Python JobStore initializes a versioned SQLite database and records initial job specifications in CREATED. It supplies unique UUIDs, UTC timestamps, parameterized SQL, explicit transactions, deterministic JSON snapshots and read-only inspection. SQLite application_id distinguishes ASEI data from unrelated databases; user_version identifies the schema. Initialization refuses a nonempty unversioned database or unknown application/schema version. Normal registration and reads do not create missing databases.

Required string fields are project_id, objective, base_commit, allowed_scope, criteria_ref, policy_ref and approval_ref. They are syntactically checked for nonempty values, not semantically validated. An approval reference is not authorization. Initial specifications have revision 1 and no update operation; this is API-level immutability, not protection against direct database modification. No agent or process can be started by this module.

## Developer tests
From the repository root, using an explicitly selected Python interpreter:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m unittest discover -s tests -v

Nine tests passed in a disposable local Linux execution environment with Python 3.13.5 and SQLite 3.46.1 using actual temporary SQLite files. No third-party dependencies, provider credentials or real agent were used. This is developer testing, not independent operational verification. Other distributions/Python versions are untested. No package or installation procedure is provided yet.

## Limits and next step
Only partial SYS-01/SDM-01 and S1-02 groundwork; no requirement or acceptance gate is claimed fully passed. The database path must be trusted and manager-owned; permission enforcement, backup/restore, size limits, full job schema and authorization verification are not implemented. Do not store secrets in specifications. Do not expose this library to untrusted callers. Schema version 1 is an initial implementation detail and must be reviewed before operational data is used; future incompatible changes require explicit migration or refusal. No production data. Next: review the applicable state transitions, add durable attempt intent and fail-closed reconciliation, then implement the generic executor and actual Codex adapter after the corresponding decisions and host checks. No real execution until applicable controls pass.

## Second increment — durable attempt intent (2026-12-17)

Schema 2 adds a job state version and an attempt ledger. Initialization migrates schema 1 transactionally, preserving job IDs and specifications. The internal AttemptStore reserves exactly one unresolved attempt globally in a database write transaction, only for a READY job with the expected state version. The attempt records job/specification identity, adapter, actor and UTC time. READY remains unchanged until actual launch can be observed; its version advances. Reopening retains the barrier. A caller that has established exclusive manager ownership may record RECOVERY_REQUIRED with actor, reason and time; repeated calls preserve the original recovery evidence and do not remove the barrier.

This is deliberately partial: there is no production transition to READY, authorization verification, worker launch, process identity observation, outcome recording, automatic crash detection, reconciliation or barrier release. Test fixtures alone set READY in temporary databases. The current schema permits only one attempt because every representable attempt is unresolved; future migration must add settled outcomes before repeated execution. Do not edit database rows manually in operation. The database and caller must remain trusted. No install or use with operational data is approved.

Developer test command above: all 16 tests passed (9 existing, 7 new) in local isolated Linux/Python 3.13.5, 0.149 s. New checks cover migration, refusal of CREATED and stale versions, persistent intent, global blocking and concurrent writers, persistent recovery and unknown attempts. These are storage tests, not process recovery or independent operational acceptance. Next: authorization/state-transition contract and observed process outcomes, then generic executor with enforced security boundaries. The full state machine remains a design draft.

## Third increment — scoped approval records (2026-12-17)

Schema 3 adds approval evidence without granting authority to existing jobs. The internal AuthorizationStore records a single explicit operator decision for a CREATED job and atomically advances its state/version to READY. The approval binds the SHA-256 digest of the stored specification (including scope and policy/criteria references), matching approval reference, adapter, executor identity, approver and UTC expiry. Attempt reservation rechecks approval, expiry, revocation, exact specification and adapter/actor in the same SQLite write transaction. Revocation retains the decision, reason, actor and timestamp, increments the job version and prevents new intent; unresolved attempts stay blocked. READY alone is never permission. No reapproval API yet; legacy READY without approval remains ineligible.

Trust boundary: this is an internal API, not authentication or a complete policy engine. The caller must already verify operator identity/authority, actual policy, dependencies and scope; a string is not proof of identity. Store and runtime must be inaccessible to agents. No actual launch, cancellation, launch-time revalidation, expiry handling for a live worker, full transition audit or state projection for revoked/expired approval is implemented. READY remains stored after revocation; it is not an eligibility claim. Before introducing launch, enforce current approval again at the actual execution boundary, serialize launch/revocation, and define active-worker termination/reconciliation. No real jobs or credentials used.

All 25 developer tests passed in local Linux with Python 3.13.5/SQLite 3.46.1 in 0.203 s. Nine new tests cover explicit approval, missing/wrong/stale/expired evidence, adapter/actor mismatch, changed specification, revocation before and after intent, duplicate approval and naive timestamps. Existing attempt tests now use the internal approval API instead of directly setting READY. This supersedes the earlier second-increment statements about absent approval APIs. No independent operational verification. Next: generic process execution with explicit argv/cwd/environment in isolated synthetic tests, then observed outcomes and launch/cancel controls. Full state machine and operational isolation remain open.
