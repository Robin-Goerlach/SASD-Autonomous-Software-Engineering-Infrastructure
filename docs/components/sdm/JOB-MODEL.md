# SDM job and attempt model

[Deutsch](JOB-MODEL.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Immutable job specification (conceptual)
| Field | Semantics |
| --- | --- |
| job_id, project_id, spec_revision | Stable identity and immutable specification version |
| objective, requirement_refs, exclusions | Authorized scope and traceability |
| base_commit, repo_identity, architecture_ref | Exact starting baseline |
| criteria_ref, policy_ref, approval_ref | Versioned criteria and authority |
| depends_on, eligible_capabilities | Prerequisites and compatible adapters |
| allowed_actions, workspace_policy, data_class | Boundaries and transfer restrictions |
| limits | Time, local compute/storage, retry and cost limits |
| expected_artifacts | Candidate and required evidence |

## Mutable execution record
State and state version; attempt ID; adapter identity/capabilities; workspace and worker identity; timestamps; resource observations; last verified checkpoint; failure classification; artifact digest; verification and approval references. Each transition and attempt is retained as audit evidence; do not overwrite history.

Validate required references and dependency cycles; reject unknown mandatory capabilities. Persist intent before launch. Updates to requirements/policy create new immutable revisions; re-evaluate existing authorization. No passwords, tokens or hidden model reasoning. JSON/YAML schemas are deferred until interface evaluation; fields are semantic requirements not a fixed wire format.

