"""Check explicit approval and fail-closed eligibility with real SQLite."""

import sqlite3
import tempfile
import unittest
from contextlib import closing
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from asei.sdm.attempts import AttemptStore
from asei.sdm.authorization import AuthorizationStore
from asei.sdm.store import StoreError
from test_store import specification


class AuthorizationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "state.sqlite"
        self.store = AuthorizationStore(self.path)
        self.store.initialize()
        self.job = self.store.register(specification())
        self.expiry = datetime.now(timezone.utc) + timedelta(hours=1)

    def approve(self, **changes):
        arguments = dict(job_id=self.job, expected_version=0,
                         approval_ref="reference-only", adapter="test",
                         executor_actor="worker", approver="owner", expires_at=self.expiry)
        arguments.update(changes)
        self.store.approve(**arguments)

    def reserve(self, adapter="test", actor="worker", version=1):
        return AttemptStore(self.path).record_intent(self.job, version, adapter, actor)

    def test_explicit_approval_persists_and_allows_intent(self):
        self.approve()
        self.assertEqual(self.store.get(self.job)["state"], "READY")
        self.assertTrue(self.reserve())

    def test_wrong_reference_and_stale_version_are_rejected(self):
        for changes in ({"approval_ref": "wrong"}, {"expected_version": 9}):
            with self.subTest(changes=changes), self.assertRaises(StoreError):
                self.approve(**changes)
        self.assertEqual(self.store.get(self.job)["state"], "CREATED")

    def test_missing_or_expired_approval_is_rejected(self):
        with self.assertRaises(StoreError):
            self.approve(expires_at=datetime.now(timezone.utc) - timedelta(seconds=1))
        # A legacy READY state without evidence must not authorize dispatch.
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE jobs SET state = 'READY', state_version = 1")
        with self.assertRaises(StoreError):
            self.reserve()

    def test_wrong_adapter_and_actor_are_rejected(self):
        self.approve()
        for adapter, actor in (("other", "worker"), ("test", "other")):
            with self.subTest(adapter=adapter, actor=actor), self.assertRaises(StoreError):
                self.reserve(adapter, actor)
        self.assertEqual(AttemptStore(self.path).unresolved(), [])

    def test_expiry_is_rechecked_at_reservation(self):
        self.approve()
        with patch("asei.sdm.authorization._utc_now", return_value=self.expiry):
            with self.assertRaises(StoreError):
                self.reserve()

    def test_changed_specification_invalidates_approval(self):
        self.approve()
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE jobs SET specification = '{}' WHERE job_id = ?", (self.job,))
        with self.assertRaises(StoreError):
            self.reserve()

    def test_revocation_prevents_reservation_and_reapproval(self):
        self.approve()
        self.store.revoke(self.job, "owner", "scope withdrawn")
        with self.assertRaises(StoreError):
            self.reserve(version=2)
        with self.assertRaises(StoreError):
            self.approve(expected_version=2)

    def test_revocation_preserves_unresolved_intent(self):
        self.approve()
        attempt = self.reserve()
        self.store.revoke(self.job, "owner", "stop requested")
        self.assertEqual(AttemptStore(self.path).unresolved()[0]["attempt_id"], attempt)

    def test_duplicate_approval_and_naive_time_are_rejected(self):
        with self.assertRaises(ValueError):
            self.approve(expires_at=datetime.now())
        self.approve()
        with self.assertRaises(StoreError):
            self.approve(expected_version=1)


if __name__ == "__main__":
    unittest.main()
