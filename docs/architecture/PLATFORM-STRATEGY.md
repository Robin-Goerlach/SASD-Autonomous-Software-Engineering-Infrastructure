# Platform strategy

[Deutsch](PLATFORM-STRATEGY.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Initial scope
Linux is the only initial runtime and evaluation target. Rocky/AlmaLinux, openSUSE and Debian/Ubuntu are intended families; test available reference host first, no support claim. Test on a disposable VM or separate host. Record distribution, kernel, architecture, tool versions and environment fingerprint.

Distinguish control host, execution worker and target build/test platform. Keep OS-specific process groups, filesystem semantics, identities, sandbox and quota mechanisms behind execution interfaces. Expose capabilities explicitly; unsupported limits must not silently degrade.

## Long-term targets
Windows and macOS, including selected older macOS versions, remain future architectural goals. A Linux control host may delegate to compatible remote workers later. Unsupported legacy OSes require explicit risk review and isolation; no claim that every OS can provide equivalent controls.

## Decision criteria
Python 3 and SQLite selected; compare service, packaging and containment mechanisms by actual footprint, recovery and enforceability. Defer GUI and cluster.


## Stage 1 scope
One local Linux control host and real Codex, one active job by default, CLI and documented service operation. Mock alone is not delivery. SQLite selected; systemd service is a design lead; verify exact mechanics. No remote worker, cross-platform runtime or distributed storage required for the first pilot.

## Current target strategy
See [development environments](DEVELOPMENT-ENVIRONMENTS.md). Independent control runtime, project accounts/paths, Linux family scope and later fake-time remote testing. No standalone mock. Remote tests do not block first UFC use. Windows/macOS remain later scope.
