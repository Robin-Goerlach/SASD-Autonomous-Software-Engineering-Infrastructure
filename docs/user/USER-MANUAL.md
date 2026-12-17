# ASEI – User manual

[Deutsch](USER-MANUAL.de.md)

**SASD Autonomous Software Engineering Infrastructure (ASEI)**  
Updated: 2026-12-17 · First installable management preview · Database schema 5

This manual is for people encountering ASEI for the first time. No knowledge of project planning, source code or coding agents is required. Basic Linux shell skills are sufficient for the exercises. Use a disposable test machine or virtual machine and synthetic data.

**Important:** The preview manages jobs and displays stored information. It does not launch development agents. It is not a production release, Stage 1 acceptance or evidence of complete process isolation. The instructions use the developer-tested installation baseline `cb26c781a0da927d1504b891ac5ea52930fdd756`. This manual itself may be in a later documentation revision.

## 1. What is ASEI?

ASEI is infrastructure for controlled AI-assisted software engineering. Its long-term purpose is to organize and supervise substantial development work and continue it across interruptions. Unlike an individual chat or coding agent, it is intended to manage jobs, approvals, resources, results and evidence persistently.

The **SASD Development Manager (SDM)** is the central operational component. It is intended to coordinate jobs and use external development agents, compilers and test programs under control. Codex is the planned first real agent; the core should remain independent of any single provider.

A future workflow would be: a human defines the objective, permitted scope, budget and acceptance criteria. SDM manages the job, checks authorization and execution conditions, starts a suitable agent, collects observations and requests independent verification. Only the resulting evidence and required human approvals permit acceptance. Interruption is not success; an unresolved attempt must not be blindly repeated.

ASEI is intended to automate operational work, not to decide company objectives, product requirements, security policy or releases by itself. It is not intended to replace Codex or circumvent its quotas, nor fundamentally replace existing version control or CI/CD.

## 2. What can I do today?

| Function | Preview status |
| --- | --- |
| Private installation and controlled removal | Usable on test systems |
| Initialize development database | Usable |
| Register and list synthetic jobs | Usable |
| Read stored status and result reports | Usable |
| Approvals, attempts and process observations | Internal developer-tested modules; no operator execution/approval commands |
| Real Codex jobs, full process-tree isolation | Not operational |
| Independent acceptance, automatic recovery and quota control | Planned or incomplete |
| Background service, web UI, automated updates, Windows/macOS | Outside this preview |

A job in this preview is a stored work order, not a running program. Users can learn the future management workflow and test installation. No real software project is modified.

## 3. Prerequisites and preparation

Use a disposable Linux VM or separate test machine, a normal non-root account and a trusted local private directory hierarchy. Untrusted processes with the same UID must not be able to access the installation or its data. No mounts inside the prefix and no concurrent management operations. Preview safeguards are not a security boundary against malicious same-UID processes.

Requirements:

- Linux with a working shell and ordinary filesystem tools (`realpath`, `mkdir`).
- Git to obtain and review source; network access for cloning or a previously reviewed local repository.
- Python 3.10 or later as the technical lower bound, with standard-library modules `venv`, `sqlite3` and `zlib`. Developer tests have used Linux with Python 3.13.5 and SQLite 3.46.1. Not all distributions or Python versions are validated.
- Write access to your private test directory and sufficient free storage. No validated hardware minimum is available yet.

The management preview requires **no Codex, Node.js, API key, database server, pip or additional Python packages**. The installer downloads nothing. Future agent operation has additional requirements.

Check:

```bash
id -u
uname -s
git --version
python3 --version
python3 -c 'import venv, sqlite3, zlib; print(sqlite3.sqlite_version)'
command -v realpath
```

`id -u` must not return 0; `uname -s` should report Linux. If a program or module is missing, install the appropriate distribution package separately through the normal package manager or ask an administrator. On Debian/Ubuntu, typical packages are `git`, `python3` and `python3-venv`; recheck actual Python and module availability. Do not install ASEI itself with sudo. Stop on errors before proceeding.

## 4. Install ASEI

See [Install project development tools on Linux](DEVELOPMENT-TOOLS.md) for the developer workstation script, distribution packages and versioned SDKs under `/opt/sasd`. The steps below install the ASEI management preview in a private directory.

### 4.1 Obtain source

Open a shell in a directory that does not contain a checkout of the same name:

```bash
git clone https://github.com/Robin-Goerlach/SASD-Autonomous-Software-Engineering-Infrastructure.git
cd SASD-Autonomous-Software-Engineering-Infrastructure
git checkout --detach cb26c781a0da927d1504b891ac5ea52930fdd756
git rev-parse HEAD
git status --short
```

The revision must match the test baseline above and `git status --short` should be empty. A revision identifies source, not its trustworthiness. Use a known trusted checkout. Keep it for removal.

### 4.2 Create the private installation

Run the following commands in the same shell. The directory `$HOME/asei-test` must be new. If it exists, deliberately choose another fresh test path; do not overwrite anything. Stop after any error.

```bash
umask 077
mkdir -m 700 "$HOME/asei-test"
base=$(realpath "$HOME/asei-test")
prefix="$base/asei-preview"
python3 -I -B tools/manage_preview.py install \
  --prefix "$prefix" --source-revision "$(git rev-parse HEAD)"
```

The installer creates a private Python environment without pip, a ZIP application, a launcher, license and inventory. No system files, services or global PATH changes. The base interpreter and standard library remain shared prerequisites; the venv is not a standalone Python distribution. The revision in the manifest is an operator-supplied label, not an independently verified signature.

Expected output (illustrative paths):

```json
{
  "launcher": "/home/test/asei-test/asei-preview/sdm",
  "manifest": "/home/test/asei-test/asei-preview/manifest.json",
  "dispatch_enabled": false
}
```

### 4.3 Separate application and data

```text
asei-test/
  asei-preview/       program files – do not modify
    runtime/          private Python environment
    sdm.pyz           application archive
    sdm               executable launcher
    LICENSE
    manifest.json     installation inventory
  state/              separate application data (create next)
    state.sqlite      job database
    job.json          example specification
```

```bash
mkdir -m 700 "$base/state"
db="$base/state/state.sqlite"
"$prefix/sdm" --help
"$prefix/sdm" --database "$db" init
"$prefix/sdm" --database "$db" list
```

Initialization returns `{"schema_version": 5, "dispatch_enabled": false}` as formatted JSON. The empty database lists no jobs and zero unresolved attempts. This passes the initial smoke test, **not** real agent execution testing.

The database requires an absolute canonical path. Its immediate parent and the file must belong to the operator and deny access to other users (typically 0700 and 0600). Symlinks, hard links and nonregular database files are refused. Never store data inside `asei-preview`.

## 5. Use ASEI – your first job

### 5.1 Write an example specification

A future job describes a bounded development objective. Today it is only stored persistently. Create a synthetic JSON file in the new test environment:

```bash
cat > "$base/state/job.json" <<'JSON'
{
  "project_id": "example-project",
  "objective": "Implement a pure addition function",
  "base_commit": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "allowed_scope": "src/example.py",
  "criteria_ref": "test-1",
  "policy_ref": "policy-1",
  "approval_ref": "reference-only"
}
JSON
```

| Field | Meaning |
| --- | --- |
| project_id | Project identifier |
| objective | Desired result |
| base_commit | Intended starting revision of the project |
| allowed_scope | Permitted work scope |
| criteria_ref | Reference to future acceptance criteria |
| policy_ref | Reference to applicable rules |
| approval_ref | Reference to intended approval, not approval itself |

The example deliberately identifies no real Git commit and no valid approval. The preview checks these values syntactically only. Exactly these seven fields are required, all nonempty strings. UTF-8, regular file, maximum 64 KiB, no duplicate keys or extra fields. Do not include credentials, personal information or production project data.

### 5.2 Register the job

```bash
"$prefix/sdm" --database "$db" submit "$base/state/job.json"
```

Example:

```json
{
  "job_id": "12345678-1234-4234-8234-123456789abc",
  "state": "CREATED",
  "dispatch_enabled": false
}
```

The actual UUID is generated automatically. Copy it for the next commands; do not use the example ID. Each successful submit creates another job. No deduplication, edit or delete command exists yet.

### 5.3 View jobs and status

```bash
"$prefix/sdm" --database "$db" list
read -r job_id
# Enter the actual returned UUID and press Enter.
"$prefix/sdm" --database "$db" status "$job_id"
"$prefix/sdm" --database "$db" report "$job_id"
```

`list` shows registered jobs. `status` displays a job summary and recorded approval evidence status. `report` adds existing attempts and observations. The new example should report CREATED, MISSING, zero unresolved attempts (globally, if only this exercise was used) and an empty attempt list.

Successful output is JSON and can later be integrated in scripts. It does not contain the full task text or raw process output. Identifiers may still be sensitive; do not publish reports indiscriminately.

### 5.4 Interpret status information

| Field/value | Meaning |
| --- | --- |
| CREATED | Job registered; no permission to execute |
| READY | Stored internal state; not permission by itself |
| RECOVERY_REQUIRED | Unresolved observation or interruption; no blind retry |
| approval_status: MISSING | No approval evidence stored |
| RECORDED / EXPIRED / REVOKED / SPECIFICATION_MISMATCH | Evidence recorded / expired / revoked / specification differs |
| spec_revision | Job specification revision (currently 1) |
| state_version | Job state version, used to reject stale changes |
| unresolved_attempts | Number of unresolved attempts across the database |
| dispatch_enabled: false | The preview does not execute jobs |
| attempts / observation | Stored attempts and process metadata if present |

Observed exit codes, PID, start/end timestamps and stop reasons are not independent acceptance. Exit code 0 does not establish correct software. Reports are database snapshots, not current OS process liveness checks.

### 5.5 Command reference

| Command | Effect |
| --- | --- |
| sdm --help | Show help |
| sdm --database FILE init | Create a database or migrate a supported schema |
| sdm --database FILE submit JSONFILE | Register an inert job |
| sdm --database FILE list | List jobs |
| sdm --database FILE status UUID | Read stored status |
| sdm --database FILE report UUID | Read status and observations |

Here sdm denotes `"$prefix/sdm"` unless a separate PATH entry is configured. FILE, JSONFILE and UUID are placeholders. The global --database option comes before the subcommand. There is deliberately no run, approve, cancel, reconcile or delete. Internal Python APIs and SQL edits are not alternate user commands.

Exit codes: 0 = success; 1 = operation refused or failed; 2 = invalid CLI arguments; 3 = unknown job in a valid database. Help is text, successful operations produce JSON on stdout and errors on stderr.

### 5.6 Continue after a restart

There is no ASEI background service. Successfully registered jobs persist in SQLite. In a new shell restore the paths:

```bash
base=$(realpath "$HOME/asei-test")
prefix="$base/asei-preview"
db="$base/state/state.sqlite"
"$prefix/sdm" --database "$db" list
```

Use the same database, not a new one, to see existing jobs. Reads neither create missing databases nor migrate them. `init` may change an existing supported schema; do not invoke it indiscriminately on older data. Before a future migration, verify consistent backup and restoration.

## 6. Uninstall and reinstall ASEI

Close all preview commands. Return to the original trusted checkout at the installation revision. Restore base and prefix if necessary. First display what would be removed:

```bash
python3 -I -B tools/manage_preview.py uninstall --prefix "$prefix"
```

The dry run reports `apply: false`, relative removal paths and `external_state_retained: true`. Review the plan. Only if it contains the expected program files, explicitly apply removal:

```bash
python3 -I -B tools/manage_preview.py uninstall --prefix "$prefix" --apply
```

The installer compares file types, modes, ownership, digests and link targets against the inventory. Changed or additional files refuse automatic removal. Links are unlinked, not followed. On conflict, do not bypass checks, edit the manifest to match or blindly delete recursively. Partial failures require manual investigation. Trust the manifest and directory hierarchy; there is no protection against concurrent hostile modifications or mount changes.

The separate data directory, database, example file, Git checkout and shared Python remain. Normal removal is not a purge. Deletion of application data is outside this procedure.

To reinstall the same reviewed revision, rerun the original install command after the previous prefix was successfully removed. Do not recreate or overwrite the existing state directory. Use list or report with the retained database. Automated upgrades, backups, rollback, migration between hosts and purge are not available yet.

## 7. Troubleshooting

| Symptom | Action |
| --- | --- |
| Missing Python or module | Recheck prerequisites; install appropriate package separately |
| Installer reports FileExistsError | Do not overwrite; choose a fresh private test path or review inventoried removal |
| sdm not found | Use exact absolute launcher `"$prefix/sdm"`; check variables |
| Root refused | Use a normal test account, not sudo |
| Database access refused | Check canonical absolute path, ownership, private modes and existing parent; do not broadly relax permissions |
| submit refused | Check JSON syntax, exactly seven fields, UTF-8, 64 KiB limit and regular file |
| Unknown job (exit 3) | Check database path and actual generated UUID |
| RECOVERY_REQUIRED / dispatch_enabled false | Do not bypass the expected barrier; no SQL manipulation or manual agent starts as substitutes |
| Removal refused | Inspect manifest, additional/changed files, links and modes; no forced removal |
| Partial installation/removal | Record path and error, investigate manually; no automatic repair claimed |

For an error report, record the exact command, exit code (immediately run `echo $?`), Git revision, OS and Python/SQLite versions. Do not include credentials, private specifications or entire databases in public bug reports. The CLI intentionally does not echo arbitrary input in error messages.

## 8. Prepare for future agent operation

This section is a read-only assessment of a prospective reference host. It is **not** a Codex installation instruction, a configuration change or approval to execute agents.

```bash
cat /etc/os-release
uname -srmo
python3 --version
python3 -c 'import sqlite3; print(sqlite3.sqlite_version)'
git --version
cat /proc/1/comm
cat /proc/self/cgroup
findmnt /sys/fs/cgroup
command -v systemd-run
command -v codex
```

If Codex is already installed on the trusted reference host, `codex --version` and `codex exec --help` can inspect the interface. Do not log in or launch a development job under this manual. Record missing programs or read-only cgroups; do not bypass them with unreviewed root commands. Program availability is not proof of isolation. Before real operation, demonstrate separate identities, protected data, external resource/network boundaries, full process-tree termination, current approval and independent verification.

### Automated read-only assessment (newer source revision)

From a trusted current checkout containing tools/check_reference_host.py, use a normal non-root account:

```bash
python3 -I -B tools/check_reference_host.py
```

This separate developer/administrator tool is not included in the pinned preview launcher. It reports JSON with Python and SQLite versions, candidate systemd/cgroup-v2 prerequisites, mount mode, visible resource controllers and PATH lookup for Codex and systemd-run. It starts neither program, contacts no provider and changes no host settings. It omits the actual cgroup membership path and executable paths. Exit 0 means the report was generated, not that the host is ready. An empty candidate_backend_blockers list does not prove delegation, isolation, credentials, operator authorization or Codex compatibility. containment_verified, codex_interface_verified and dispatch_enabled remain false. Review the report before sharing. Missing or unknown prerequisites must be investigated without bypassing restrictions. The original installation baseline above remains unchanged.

### Newer development source: schema 7

The pinned installation exercise above still uses schema 5. The newer source adds stdin_requested, stdin_written and stdin_status to report observations (byte counts and transport status, not prompt content). For old observations all three fields are null (historical evidence unavailable); this differs from an explicit NOT_REQUESTED. ALL_BYTES_WRITTEN does not prove that the recipient read or understood the data. The current source additionally stores internal invocation digests in schema 7; no operator-facing planning, approval or launch command is introduced. A fresh schema-7 database returns schema_version 7 from init. Do not mix the pinned schema-5 installation or schema-6 software with a schema-7 database: older software refuses newer schemas. Migration is explicit via the newer init and intended only for disposable test data at this stage; preserve and verify a consistent backup first. No downgrade, production migration or dispatch is authorized. The pinned install/remove exercise is unchanged.

## 9. Further information

- [Project status](../../PROJECT-STATUS.md) – actual implementation progress.
- [Roadmap](../../ROADMAP.md) – planned milestones, not existing capabilities.
- [Preview installation](../operations/PREVIEW-INSTALLATION.md) – technical installation details.
- [Management CLI](../components/sdm/MANAGEMENT-CLI.md) – command details.
- [Implementation evidence](../components/sdm/FIRST-INCREMENT.md) – developer tests and limits.
- [Documentation index](../README.md) – architecture, requirements, security and development.

## 10. Maintain this manual

This manual is the user entry point, not the requirements specification. Maintain both languages alongside new or changed user-facing functions, prerequisites, installation/removal procedures, error handling and limitations. Examples must match actual available functionality. Planned functions must remain clearly marked. Before a new installable revision, review examples, commands and expected results; distinguish developer tests from independent operational acceptance.
