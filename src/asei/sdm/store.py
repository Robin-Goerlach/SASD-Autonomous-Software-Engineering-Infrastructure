"""Persistent SDM job registration, without execution authority."""

import json
import sqlite3
import uuid
from contextlib import closing, contextmanager
from datetime import datetime, timezone
from pathlib import Path


SCHEMA_VERSION = 7
APPLICATION_ID = 0x41534549  # ASCII ASEI; distinguish our database from other SQLite files.
REQUIRED_FIELDS = (
    "project_id", "objective", "base_commit", "allowed_scope",
    "criteria_ref", "policy_ref", "approval_ref",
)


class StoreError(Exception):
    """The store cannot safely perform the requested operation."""


class JobStore:
    """Register and inspect immutable initial job specifications.

    An approval reference is evidence to be checked by a future policy layer,
    not permission to execute. This module has no dispatch operation.
    The caller must supply a protected, manager-owned database location.
    """

    def __init__(self, path):
        self.path = Path(path).absolute()

    @contextmanager
    def _connection(self, mode):
        # URI mode 'rw' prevents a typo in a read/register command from
        # silently creating a new empty database. Only initialize may create it.
        uri = self.path.as_uri() + "?mode=" + mode
        with closing(sqlite3.connect(uri, uri=True, isolation_level=None)) as db:
            db.row_factory = sqlite3.Row
            db.execute("PRAGMA foreign_keys = ON")
            yield db

    @staticmethod
    def _check_version(db):
        version = db.execute("PRAGMA user_version").fetchone()[0]
        application_id = db.execute("PRAGMA application_id").fetchone()[0]
        if application_id != APPLICATION_ID:
            raise StoreError("Not an ASEI database")
        if version != SCHEMA_VERSION:
            raise StoreError(f"Unsupported schema version: {version}")

    def initialize(self):
        """Create the initial schema atomically; refuse unknown databases."""
        with self._connection("rwc") as db:
            # Acquire the write lock before inspecting the schema so concurrent
            # initializations cannot both decide that the database is empty.
            db.execute("BEGIN IMMEDIATE")
            try:
                version = db.execute("PRAGMA user_version").fetchone()[0]
                if version == 0:
                    application_id = db.execute("PRAGMA application_id").fetchone()[0]
                    objects = db.execute(
                        "SELECT name FROM sqlite_master"
                    ).fetchall()
                    if objects or application_id != 0:
                        raise StoreError("Refusing a nonempty unversioned database")
                    db.execute("""
                        CREATE TABLE jobs (
                            job_id TEXT PRIMARY KEY NOT NULL,
                            spec_revision INTEGER NOT NULL CHECK (spec_revision = 1),
                            specification TEXT NOT NULL,
                            created_at TEXT NOT NULL,
                            state TEXT NOT NULL CHECK (state = 'CREATED')
                        )
                    """)
                    db.execute(f"PRAGMA application_id = {APPLICATION_ID}")
                    db.execute("PRAGMA user_version = 1")
                    version = 1
                if version == 1:
                    if db.execute("PRAGMA application_id").fetchone()[0] != APPLICATION_ID:
                        raise StoreError("Not an ASEI database")
                    self._migrate_v1(db)
                    version = 2
                if version == 2:
                    if db.execute("PRAGMA application_id").fetchone()[0] != APPLICATION_ID:
                        raise StoreError("Not an ASEI database")
                    self._migrate_v2(db)
                    version = 3
                if version == 3:
                    if db.execute("PRAGMA application_id").fetchone()[0] != APPLICATION_ID:
                        raise StoreError("Not an ASEI database")
                    self._migrate_v3(db)
                    version = 4
                if version == 4:
                    if db.execute("PRAGMA application_id").fetchone()[0] != APPLICATION_ID:
                        raise StoreError("Not an ASEI database")
                    self._migrate_v4(db)
                    version = 5
                if version == 5:
                    if db.execute("PRAGMA application_id").fetchone()[0] != APPLICATION_ID:
                        raise StoreError("Not an ASEI database")
                    self._migrate_v5(db)
                    version = 6
                if version == 6:
                    if db.execute("PRAGMA application_id").fetchone()[0] != APPLICATION_ID:
                        raise StoreError("Not an ASEI database")
                    self._migrate_v6(db)
                else:
                    self._check_version(db)
                db.commit()
            except BaseException:
                db.rollback()
                raise

    @staticmethod
    def _migrate_v1(db):
        """Preserve v1 jobs while introducing versions and durable intent.

        The caller owns a write transaction. A failure rolls back both the
        schema and data changes; the previous database remains readable.
        """
        # The old CHECK constraint only allows CREATED, so extending it
        # requires a table rebuild rather than a simple ADD COLUMN.
        db.execute("ALTER TABLE jobs RENAME TO jobs_v1")
        db.execute("""
            CREATE TABLE jobs (
                job_id TEXT PRIMARY KEY NOT NULL,
                spec_revision INTEGER NOT NULL CHECK (spec_revision = 1),
                specification TEXT NOT NULL,
                created_at TEXT NOT NULL,
                state TEXT NOT NULL CHECK (state IN ('CREATED', 'READY', 'RECOVERY_REQUIRED')),
                state_version INTEGER NOT NULL DEFAULT 0 CHECK (state_version >= 0)
            )
        """)
        db.execute("""
            INSERT INTO jobs (job_id, spec_revision, specification, created_at, state)
            SELECT job_id, spec_revision, specification, created_at, state FROM jobs_v1
        """)
        db.execute("DROP TABLE jobs_v1")
        db.execute("""
            CREATE TABLE attempts (
                attempt_id TEXT PRIMARY KEY NOT NULL,
                job_id TEXT NOT NULL REFERENCES jobs(job_id),
                spec_revision INTEGER NOT NULL CHECK (spec_revision = 1),
                adapter TEXT NOT NULL,
                actor TEXT NOT NULL,
                created_at TEXT NOT NULL,
                status TEXT NOT NULL CHECK (status IN ('INTENT', 'RECOVERY_REQUIRED')),
                recovery_actor TEXT,
                recovery_reason TEXT,
                recovery_at TEXT
            )
        """)
        # Every currently representable attempt is unresolved. A future
        # migration will add settled outcomes and narrow this uniqueness rule.
        db.execute("CREATE UNIQUE INDEX one_unresolved_attempt ON attempts ((1))")
        db.execute("PRAGMA user_version = 2")

    @staticmethod
    def _migrate_v2(db):
        """Add protected approval evidence without granting existing jobs authority."""
        db.execute("""
            CREATE TABLE approvals (
                job_id TEXT PRIMARY KEY NOT NULL REFERENCES jobs(job_id),
                spec_digest TEXT NOT NULL,
                approval_ref TEXT NOT NULL,
                adapter TEXT NOT NULL,
                executor_actor TEXT NOT NULL,
                approver TEXT NOT NULL,
                approved_at TEXT NOT NULL,
                expires_at TEXT NOT NULL,
                revoked_at TEXT,
                revoked_by TEXT,
                revocation_reason TEXT
            )
        """)
        db.execute("PRAGMA user_version = 3")

    @staticmethod
    def _migrate_v3(db):
        """Add observations without declaring any old attempt settled."""
        db.execute("""
            CREATE TABLE process_observations (
                attempt_id TEXT PRIMARY KEY NOT NULL REFERENCES attempts(attempt_id),
                observer TEXT NOT NULL,
                recorded_at TEXT NOT NULL,
                outcome TEXT NOT NULL CHECK (outcome IN
                    ('START_FAILED', 'EXITED', 'TIMED_OUT', 'RECOVERY_REQUIRED')),
                pid INTEGER,
                returncode INTEGER,
                started_at TEXT,
                ended_at TEXT NOT NULL,
                stdout_retained INTEGER NOT NULL CHECK (stdout_retained >= 0),
                stderr_retained INTEGER NOT NULL CHECK (stderr_retained >= 0),
                stdout_discarded INTEGER NOT NULL CHECK (stdout_discarded >= 0),
                stderr_discarded INTEGER NOT NULL CHECK (stderr_discarded >= 0),
                output_complete INTEGER NOT NULL CHECK (output_complete IN (0, 1))
            )
        """)
        db.execute("PRAGMA user_version = 4")

    @staticmethod
    def _migrate_v4(db):
        """Retain old observations without inventing their stop reasons."""
        db.execute("""
            ALTER TABLE process_observations ADD COLUMN stop_reason TEXT
            CHECK (stop_reason IN ('TIMEOUT', 'CANCEL_REQUESTED'))
        """)
        db.execute("PRAGMA user_version = 5")

    @staticmethod
    def _migrate_v5(db):
        """Preserve old observations: NULL means no historical transport evidence."""
        db.execute("ALTER TABLE process_observations ADD COLUMN stdin_requested INTEGER")
        db.execute("ALTER TABLE process_observations ADD COLUMN stdin_written INTEGER")
        db.execute("ALTER TABLE process_observations ADD COLUMN stdin_status TEXT")
        db.execute("PRAGMA user_version = 6")

    @staticmethod
    def _migrate_v6(db):
        """Old approvals and attempts remain unbound, never launch tokens."""
        db.execute("ALTER TABLE approvals ADD COLUMN invocation_digest TEXT")
        db.execute("ALTER TABLE attempts ADD COLUMN invocation_digest TEXT")
        db.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")

    def register(self, specification):
        """Persist a new job in CREATED; never infer or grant authorization."""
        if not isinstance(specification, dict):
            raise ValueError("Job specification must be a JSON object")
        for field in REQUIRED_FIELDS:
            value = specification.get(field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Missing or invalid field: {field}")
        # Store a detached, deterministic JSON snapshot. Subsequent changes to
        # the caller's dictionary must not change the recorded specification.
        snapshot = json.dumps(specification, sort_keys=True, allow_nan=False)
        job_id = str(uuid.uuid4())
        created_at = datetime.now(timezone.utc).isoformat()
        with self._connection("rw") as db:
            self._check_version(db)
            db.execute("BEGIN IMMEDIATE")
            try:
                db.execute(
                    "INSERT INTO jobs (job_id, spec_revision, specification, created_at, state) VALUES (?, 1, ?, ?, 'CREATED')",
                    (job_id, snapshot, created_at),
                )
                db.commit()
            except BaseException:
                db.rollback()
                raise
        return job_id

    @staticmethod
    def _decode(row):
        result = dict(row)
        result["specification"] = json.loads(result["specification"])
        return result

    def get(self, job_id):
        """Return a detached job record, or None if the ID is unknown."""
        with self._connection("ro") as db:
            self._check_version(db)
            row = db.execute(
                "SELECT * FROM jobs WHERE job_id = ?", (job_id,)
            ).fetchone()
            return None if row is None else self._decode(row)

    def list_jobs(self):
        """Return registered jobs in deterministic creation order."""
        with self._connection("ro") as db:
            self._check_version(db)
            rows = db.execute("SELECT * FROM jobs ORDER BY created_at, job_id")
            return [self._decode(row) for row in rows]
