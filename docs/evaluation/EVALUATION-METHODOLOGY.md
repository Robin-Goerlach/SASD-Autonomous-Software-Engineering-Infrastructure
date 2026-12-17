# Evaluation methodology

[Deutsch](EVALUATION-METHODOLOGY.de.md)

> Phase 0 working draft · 2026-12-16 · No implementation or test result claimed.

## Experimental design
Prepare a disposable Linux VM with synthetic repository, small deterministic task (e.g. implement a pure function from fixed requirements), protected acceptance tests and mock adapter where supported. Pin candidate commit, OS/tool versions, configuration, policy, fixture commit and test catalog revision. Do not install unreviewed candidates on production hosts or use real secrets.

Run the same scenarios against each candidate; document unsupported capabilities and deviations. Establish a normal baseline, inject one fault at a time, observe job/worker/artifact state, recheck policy, capture sanitized evidence and restore clean environment. Repeat failures where feasible to distinguish reproducible behavior from chance.

## Evidence levels
E0 unknown; E1 documentation claim; E2 code-inspected behavior; E3 reproduced controlled experiment; E4 independently repeated experiment. Record status separately: pass, partial, fail, unknown, not applicable. A claim at E1 cannot be treated as an E3 pass.

Mandatory criteria are gates. Rank non-mandatory factors only after checking gates: maintainability, installation/operator effort, resource footprint, portability, interface stability, licensing and cost. Measure elapsed time, operator interventions, CPU/RAM/storage and provider consumption when observable; record units and uncertainty.

## Result record
Candidate/version, date, tester, environment, test ID, prerequisite, steps, expected result, observed result, artifact digest and log reference, outcome/evidence level, limitations, repeatability, cleanup and reviewer. Sanitize all output before publishing. See [catalog](TEST-CATALOG.md) and [results index](results/README.md).


## Incremental use as evidence
Focused candidate comparison is not an exhaustive prerequisite. Test harmless real commands and actual Codex from the first vertical slice; fixtures for deterministic fault injection only. Use UFC as real pilot after applicable gates, measure actual work and operational burden against prior manual process. Record hypotheses, counterevidence, decisions and follow-up; fake-time remote later. E3/E4 evidence for a second real adapter is needed to claim provider portability. Lifecycle tests include uninstall and migration; exact environments and artifacts pinned. See [implementation brief](../strategy/IMPLEMENTATION-BRIEF.md).
