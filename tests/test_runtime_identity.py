"""Check real filesystem observations using disposable synthetic files."""

import hashlib
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from asei.sdm.runtime_identity import (MAX_PROFILE_BYTES, RuntimeIdentityError,
                                       verify_runtime_file)


class RuntimeIdentityTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.file = self.root / 'runtime'
        self.data = b'synthetic-runtime-profile'
        self.file.write_bytes(self.data)
        self.file.chmod(0o600)
        self.digest = hashlib.sha256(self.data).hexdigest()

    def verify(self, path=None, digest=None, **options):
        return verify_runtime_file(str(path or self.file), digest or self.digest, **options)

    def test_real_file_identity_is_observed_without_content(self):
        result = self.verify()
        info = self.file.stat()
        self.assertEqual((result.sha256, result.size), (self.digest, len(self.data)))
        self.assertEqual((result.device, result.inode, result.owner, result.mode),
                         (info.st_dev, info.st_ino, info.st_uid, 0o600))
        self.assertNotIn(self.data.decode(), repr(result))

    def test_executable_is_observed_not_executed(self):
        self.file.chmod(0o700)
        self.assertEqual(self.verify(executable=True).mode, 0o700)

    def test_executable_requires_permission_bit(self):
        with self.assertRaises(RuntimeIdentityError):
            self.verify(executable=True)

    def test_changed_content_is_rejected(self):
        self.file.write_bytes(b'changed')
        with self.assertRaises(RuntimeIdentityError):
            self.verify()

    def test_symlink_file_and_ancestor_are_rejected(self):
        alias = self.root / 'alias'
        alias.symlink_to(self.file)
        with self.assertRaises(RuntimeIdentityError):
            self.verify(alias)
        sub = self.root / 'sub'
        sub.mkdir()
        (sub / 'runtime').write_bytes(self.data)
        directory_alias = self.root / 'directory-alias'
        directory_alias.symlink_to(sub, target_is_directory=True)
        with self.assertRaises(RuntimeIdentityError):
            self.verify(directory_alias / 'runtime')

    def test_hardlink_rejected(self):
        os.link(self.file, self.root / 'alias')
        with self.assertRaises(RuntimeIdentityError):
            self.verify()

    def test_writable_or_privileged_file_rejected(self):
        for mode in (0o620, 0o602, 0o4600, 0o2600):
            with self.subTest(mode=mode):
                self.file.chmod(mode)
                with self.assertRaises(RuntimeIdentityError):
                    self.verify()

    def test_writable_ancestor_rejected(self):
        self.root.chmod(0o777)
        try:
            with self.assertRaises(RuntimeIdentityError):
                self.verify()
        finally:
            self.root.chmod(0o700)

    def test_fifo_and_directory_rejected_without_opening(self):
        fifo = self.root / 'fifo'
        os.mkfifo(fifo)
        for path in (fifo, self.root):
            with self.subTest(path=path), self.assertRaises(RuntimeIdentityError):
                self.verify(path)

    def test_empty_oversized_and_missing_files_are_rejected(self):
        for size in (0, MAX_PROFILE_BYTES + 1):
            self.file.write_bytes(b'x' * size)
            with self.assertRaises(RuntimeIdentityError):
                self.verify()
        self.file.unlink()
        with self.assertRaises(RuntimeIdentityError):
            self.verify()

    def test_mutation_during_read_rejected(self):
        original_read = os.read
        mutated = False

        def read_and_change(fd, size):
            nonlocal mutated
            chunk = original_read(fd, size)
            if not mutated:
                mutated = True
                self.file.write_bytes(self.data + b'changed')
            return chunk

        with patch('asei.sdm.runtime_identity.os.read', side_effect=read_and_change):
            with self.assertRaises(RuntimeIdentityError):
                self.verify()
        self.assertTrue(mutated)

    def test_invalid_path_digest_and_root_are_refused(self):
        for path, digest in (('relative', self.digest), ('/tmp/../tmp/file', self.digest),
                             (str(self.file), 'invalid')):
            with self.subTest(path=path), self.assertRaises(RuntimeIdentityError):
                verify_runtime_file(path, digest)
        with patch('asei.sdm.runtime_identity.os.geteuid', return_value=0):
            with self.assertRaises(RuntimeIdentityError):
                self.verify()


if __name__ == '__main__':
    unittest.main()
