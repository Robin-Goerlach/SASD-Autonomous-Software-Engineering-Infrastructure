# Independent verification strategy

[Deutsch](VERIFICATION-STRATEGY.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Independence and evidence
The verifier is not the implementing agent. Protect acceptance criteria and verification configuration from modification by candidate production. Run candidate builds and tests in separate disposable environments; isolate credentials and writes. The verifier emits observations rather than accepting on behalf of an unauthorized authority.

## Levels
Use syntax/build, static checks, unit/integration/regression tests, functional requirements, architecture and dependency checks, security/privacy checks, documentation and UI acceptance as appropriate. Reproducible builds and independent human review are risk-dependent. AI review complements deterministic checks; it does not replace them.

## Evidence contract
Record job and attempt IDs, requirement and policy revisions, candidate digest or commit, verifier identity/version, test configuration and environment, timestamp, outcome (PASS/FAIL/SKIPPED/INCONCLUSIVE/NOT_APPLICABLE), sanitized logs and limitations. Evidence must be bound to exact inputs; changed candidate or criteria invalidates affected results. Store protected records with integrity checks.

## Acceptance
Mandatory checks must pass. Failure, missing evidence or inconclusive result blocks acceptance; exceptions require explicit authorized decision and rationale, not test weakening. Correction is a new bounded attempt against unchanged approved criteria, or a separately approved criteria revision. A valid verification result is necessary but does not supersede required human approval.

See [acceptance criteria](ACCEPTANCE-CRITERIA.md).

