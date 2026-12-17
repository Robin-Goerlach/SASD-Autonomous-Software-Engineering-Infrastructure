"""Initial SDM management CLI; deliberately no approval or execution commands."""

import argparse
import json
import os
import sqlite3
import stat
import sys
from pathlib import Path

from .reporting import ReportStore
from .store import REQUIRED_FIELDS, SCHEMA_VERSION, JobStore, StoreError

MAX_SPEC_BYTES = 64 * 1024


def _private_database(path):
    """Require a local, manager-owned private directory and database file.

    This is a local misuse guard, not a sandbox. The operator must select a
    trusted ancestor hierarchy; another process with the same UID is trusted.
    """
    path = Path(path)
    if not path.is_absolute() or path != path.resolve():
        raise ValueError("Database requires an absolute, canonical, non-symlink path")
    parent = path.parent.stat()
    if (not stat.S_ISDIR(parent.st_mode) or parent.st_uid != os.geteuid()
            or parent.st_mode & 0o077):
        raise ValueError("Database parent must be an owner-only directory")
    try:
        info = path.lstat()
    except FileNotFoundError:
        return path
    if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.geteuid()
            or info.st_mode & 0o077 or info.st_nlink != 1):
        raise ValueError("Database must be an owner-only regular file without hard links")
    return path


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


def _load_spec(path):
    # Nonblocking open avoids hanging on a named pipe. Limit input before
    # decoding it and reject ambiguous or unsupported fields in this version.
    fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    with os.fdopen(fd, "rb") as source:
        if not stat.S_ISREG(os.fstat(source.fileno()).st_mode):
            raise ValueError("Specification must be a regular file")
        raw = source.read(MAX_SPEC_BYTES + 1)
    if len(raw) > MAX_SPEC_BYTES:
        raise ValueError("Specification exceeds 64 KiB")
    spec = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object)
    if not isinstance(spec, dict) or set(spec) != set(REQUIRED_FIELDS):
        raise ValueError("Specification must contain exactly the seven supported fields")
    if not all(isinstance(value, str) and value.strip() for value in spec.values()):
        raise ValueError("All specification fields must be nonempty strings")
    return spec


def _parser():
    parser = argparse.ArgumentParser(prog="sdm", description=__doc__)
    parser.add_argument("--database", required=True, help="Absolute private SQLite file")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init", help="Initialize or migrate a development database")
    submit = commands.add_parser("submit", help="Register an inert CREATED job")
    submit.add_argument("specification", help="UTF-8 JSON specification file")
    commands.add_parser("list", help="List registered jobs")
    for name in ("status", "report"):
        command = commands.add_parser(name, help="Read a stored job snapshot")
        command.add_argument("job_id")
    return parser


def main(argv=None):
    """Return a stable exit code; emit JSON only on successful operations."""
    args = _parser().parse_args(argv)
    if os.geteuid() == 0:
        print("sdm: root execution is not permitted", file=sys.stderr)
        return 1
    # The standalone CLI owns its process-wide umask; restore it for callers
    # embedding main in a test. It is not safe to change it in a threaded host.
    previous_umask = os.umask(0o077)
    try:
        path = _private_database(args.database)
        if args.command == "init":
            JobStore(path).initialize()
            result = {"schema_version": SCHEMA_VERSION, "dispatch_enabled": False}
        elif args.command == "submit":
            job_id = JobStore(path).register(_load_spec(args.specification))
            result = {"job_id": job_id, "state": "CREATED", "dispatch_enabled": False}
        elif args.command == "list":
            result = ReportStore(path).overview()
        else:
            result = ReportStore(path).inspect(args.job_id, args.command == "report")
            if result is None:
                print("sdm: job not found", file=sys.stderr)
                return 3
        print(json.dumps(result, ensure_ascii=True, indent=2, allow_nan=False))
        return 0
    except (OSError, sqlite3.Error, StoreError, ValueError, RecursionError, RuntimeError, KeyError, TypeError):
        # Do not echo arbitrary input, filenames or database contents in errors.
        print("sdm: operation refused or failed; check database and input requirements",
              file=sys.stderr)
        return 1
    finally:
        os.umask(previous_umask)


if __name__ == "__main__":
    raise SystemExit(main())
