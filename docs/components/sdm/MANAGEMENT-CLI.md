# SDM management CLI — development preview

[Deutsch](MANAGEMENT-CLI.de.md)

This is the initial local management interface, not the operational SDM release. It cannot launch, approve, cancel or reconcile jobs. Use only a trusted non-root operator, trusted source checkout and private disposable development data. Do not enter credentials or secrets.

## Try from the source tree

From the repository root, using an explicitly selected Python interpreter (tested Python 3.13.5 on Linux):

```bash
export PYTHONPATH="$PWD/src"
umask 077
state_dir=$(mktemp -d)
db="$state_dir/state.sqlite"
python3 -m asei.sdm.cli --database "$db" init
```

The database path must be absolute and canonical (no symlinks), with an owner-only parent directory and regular owner-only file, no hard links. Select trusted ancestors; the CLI does not isolate same-UID processes or verify ACLs, mounts or host containment. Existing development databases may be migrated by init; read commands neither initialize nor migrate. For an installed sdm launcher, see [preview installation](../../operations/PREVIEW-INSTALLATION.md).

Create a synthetic job.json file with exactly these seven nonempty string fields (the example is not an approval or a verified Git revision):

```json
{
  "project_id": "synthetic-project",
  "objective": "Add a pure function",
  "base_commit": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "allowed_scope": "src/example.py",
  "criteria_ref": "test-1",
  "policy_ref": "policy-1",
  "approval_ref": "reference-only"
}
```

```bash
python3 -m asei.sdm.cli --database "$db" submit job.json
python3 -m asei.sdm.cli --database "$db" list
# Replace JOB_ID with the returned UUID:
python3 -m asei.sdm.cli --database "$db" status JOB_ID
python3 -m asei.sdm.cli --database "$db" report JOB_ID
```

The JSON input must be a regular UTF-8 file of at most 64 KiB; duplicate keys and unknown fields are rejected. Only syntactic validation is implemented. No command grants execution permission.

## Output and exit codes

Success: JSON on stdout and exit 0. Operation refusal/failure: generic message on stderr, exit 1. Invalid command or CLI arguments: exit 2. Unknown job in an existing valid database: exit 3. Help is ordinary argparse text. Report fields include stored job state/version, approval evidence status, attempt count and observation metadata. RECORDED is not proof of eligibility; READY is not permission. dispatch_enabled is always false. A report contains a consistent database snapshot, not an OS process liveness check. Identifiers may be sensitive; do not publish output indiscriminately.

## Tests and limitations

Run as a non-root user from the checkout root:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m unittest discover -s tests -v
```

See [increment evidence](FIRST-INCREMENT.md) for verified scope and test results. A private install/remove procedure is documented separately; no service, operational dispatcher, real Codex adapter or external containment is available in this preview. No production use.

Schema 6 introduced stdin_requested, stdin_written and stdin_status to report observations; all NULL for historical rows without transport evidence. The report still does not expose prompt content or establish receipt. Current source schema 7 additionally stores internal invocation digests, without new CLI commands. The original pinned installation uses schema 5; keep databases compatible with the program revision, and do not migrate operational data.
