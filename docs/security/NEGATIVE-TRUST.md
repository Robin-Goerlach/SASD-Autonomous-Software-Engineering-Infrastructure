# Negative Trust in ASEI

[Deutsch](NEGATIVE-TRUST.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

Trust starts unestablished. It is not a permanent property of a provider, agent or repository. A trust grant is a bounded decision based on attributable evidence, identity, scope, validity period and policy. Absence of evidence is not evidence of maliciousness, but does not confer authority.

## Lifecycle
1. Establish identity and required capability; classify data and action risk.
2. Collect current evidence (approved revision, environment attestation or measured controls as applicable).
3. Evaluate policy and grant the smallest necessary authority for a defined interval.
4. Monitor relevant observations; re-evaluate on revision, identity, environment or policy changes.
5. Expire or revoke trust on time, violation or uncertainty; stop further actions and reconcile outstanding work.
6. Re-establish trust only via new evidence and authorized decision.

## Enforcement
Keep trust and policy records separate from agent-controlled files. Use independently checked artifacts, scoped OS identities, credentials and explicit authorization. A successful test increases confidence in a specific property only; it does not grant blanket authority. Time-based trust decay is a proposed policy mechanism; exact durations require threat analysis and evaluation. No numerical trust score is selected.

See [threat model](THREAT-MODEL.md) and [governance](../governance/AUTONOMY-MODEL.md).

