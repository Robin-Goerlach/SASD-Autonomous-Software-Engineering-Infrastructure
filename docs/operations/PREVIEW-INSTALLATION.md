# First private test installation — management-only ASEI preview

[Deutsch](PREVIEW-INSTALLATION.de.md)

Developer-tested 2026-12-17. Recommended only for a disposable Linux VM and synthetic data; not a release, not Stage 1 acceptance and no agent execution. Requires non-root operator, trusted clean Git checkout, Python 3.10+ with venv, sqlite3 and zlib. Tested only on Linux/Python 3.13.5/SQLite 3.46.1.

## Install and smoke test
Run from the intended clean checkout root; verify the revision before installing. Use a new private test directory. Stop if a command fails; do not overwrite an existing directory.

```bash
git status --short
python3 --version
python3 -c 'import sqlite3, venv, zlib; print(sqlite3.sqlite_version)'
umask 077
mkdir -m 700 "$HOME/asei-test"
base=$(realpath "$HOME/asei-test")
prefix="$base/asei-preview"
python3 -I -B tools/manage_preview.py install \
  --prefix "$prefix" --source-revision "$(git rev-parse HEAD)"
mkdir -m 700 "$base/state"
db="$base/state/state.sqlite"
"$prefix/sdm" --help
"$prefix/sdm" --database "$db" init
"$prefix/sdm" --database "$db" list
```

Expected init for the original tested installation baseline: schema_version 5 and dispatch_enabled false. Current development source uses schema 7; do not open schema-7 data with a schema-5 or schema-6 installation. No production migration or downgrade supported. List: no jobs, zero unresolved attempts. For synthetic registration see [management CLI](../components/sdm/MANAGEMENT-CLI.md); replace source invocation with "$prefix/sdm". No approve/run/cancel. No secrets or operational data.

The installer creates runtime (venv without pip, shared base interpreter/stdlib), sdm.pyz, sdm launcher, LICENSE, manifest.json. No root, downloads, system files, services or global PATH changes. The manifest records entry type, mode, owner/group, regular-file SHA-256, link target, Python and operator-supplied source revision label (not independently verified). Keep source and manifest. No data under prefix.

## Remove and reinstall
Close preview commands before removal. Review the dry run first.

```bash
python3 -I -B tools/manage_preview.py uninstall --prefix "$prefix"
# Review / Plan prüfen before applying:
python3 -I -B tools/manage_preview.py uninstall --prefix "$prefix" --apply
```

Changed/unlisted files and unsafe types refuse removal. Links are unlinked, not followed. External state, database, checkout and shared Python remain. Reinstall can read compatible retained data. Trust private canonical hierarchy, no mounts inside prefix, no concurrent changes or untrusted same-UID processes. Manifest is not a signature; not race-proof against hostile modifications. Partial failures require manual inspection, no automatic repair or cleanup. No upgrade, backup, rollback, migration or purge automation. See [evidence](../components/sdm/FIRST-INCREMENT.md). Next: reference host and actual containment/Codex assessment; dispatch stays disabled.
