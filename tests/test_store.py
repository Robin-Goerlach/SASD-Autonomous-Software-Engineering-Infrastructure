"""Exercise real SQLite files using only synthetic job specifications."""

import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from asei.sdm.store import JobStore, StoreError


def specification():
    return {
        "project_id": "synthetic", "objective": "Add a pure function",
        "base_commit": "a" * 40, "allowed_scope": "src/example.py",
        "criteria_ref": "test-1", "policy_ref": "policy-1",
        "approval_ref": "reference-only",
    }


class JobStoreTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "state.sqlite"
        self.store = JobStore(self.path)

    def test_registration_survives_reopen(self):
        self.store.initialize()
        spec = specification()
        job_id = self.store.register(spec)
        spec["objective"] = "Changed after registration"
        record = JobStore(self.path).get(job_id)
        self.assertEqual(record["specification"], specification())
        self.assertEqual(record["state"], "CREATED")
        self.assertEqual(record["spec_revision"], 1)

    def test_missing_fields_do_not_create_jobs(self):
        self.store.initialize()
        for field in specification():
            spec = specification()
            del spec[field]
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.store.register(spec)
        self.assertEqual(self.store.list_jobs(), [])

    def test_initialization_is_idempotent(self):
        self.store.initialize()
        job_id = self.store.register(specification())
        self.store.initialize()
        self.assertEqual(self.store.list_jobs()[0]["job_id"], job_id)

    def test_unknown_id_and_distinct_jobs(self):
        self.store.initialize()
        self.assertIsNone(self.store.get("unknown"))
        first = self.store.register(specification())
        second = self.store.register(specification())
        self.assertNotEqual(first, second)
        self.assertEqual(len(self.store.list_jobs()), 2)

    def test_read_and_register_do_not_create_database(self):
        with self.assertRaises(sqlite3.OperationalError):
            self.store.get("unknown")
        with self.assertRaises(sqlite3.OperationalError):
            self.store.register(specification())
        self.assertFalse(self.path.exists())

    def test_unknown_version_is_rejected(self):
        self.store.initialize()
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("PRAGMA user_version = 99")
        with self.assertRaises(StoreError):
            self.store.initialize()
        with self.assertRaises(StoreError):
            self.store.list_jobs()

    def test_foreign_unversioned_database_is_preserved(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("CREATE TABLE unrelated (value TEXT)")
            db.execute("INSERT INTO unrelated VALUES ('preserve me')")
        with self.assertRaises(StoreError):
            self.store.initialize()
        with closing(sqlite3.connect(self.path)) as db, db:
            self.assertEqual(db.execute("SELECT value FROM unrelated").fetchone()[0],
                             "preserve me")

    def test_foreign_database_with_same_schema_version_is_rejected(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("PRAGMA user_version = 1")
        with self.assertRaises(StoreError):
            self.store.initialize()

    def test_sql_injection_like_values_are_data(self):
        self.store.initialize()
        spec = specification()
        spec["objective"] = "'); DROP TABLE jobs; --"
        job_id = self.store.register(spec)
        self.assertEqual(self.store.get(job_id)["specification"], spec)
        self.assertIsNone(self.store.get("' OR 1=1 --"))


if __name__ == "__main__":
    unittest.main()
