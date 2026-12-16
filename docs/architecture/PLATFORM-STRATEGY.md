# Platform strategy

[Deutsch](PLATFORM-STRATEGY.de.md)

> Phase 0 working draft · 2026-12-16 · Not an approved implementation specification.

## Initial scope
Linux is the only initial runtime and evaluation target. Debian is a proposed reference, not a minimum-version commitment. Test on a disposable VM or separate host. Record distribution, kernel, architecture, tool versions and environment fingerprint.

Distinguish control host, execution worker and target build/test platform. Keep OS-specific process groups, filesystem semantics, identities, sandbox and quota mechanisms behind execution interfaces. Expose capabilities explicitly; unsupported limits must not silently degrade.

## Long-term targets
Windows and macOS, including selected older macOS versions, remain future architectural goals. A Linux control host may delegate to compatible remote workers later. Unsupported legacy OSes require explicit risk review and isolation; no claim that every OS can provide equivalent controls.

## Decision criteria
Compare Python/Go/other implementations, SQLite or durable workflow engines, systemd/cgroups and VM/container isolation using measured footprint, recovery semantics, enforceability and maintainability. No language or isolation stack is mandated in Phase 0. Defer distributed clusters and GUI until validated demand.

