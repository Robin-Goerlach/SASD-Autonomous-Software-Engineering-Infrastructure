"""Read-only observations of protected runtime files, not execution authority."""

import hashlib
import os
import re
import stat
from contextlib import contextmanager
from dataclasses import dataclass


MAX_EXECUTABLE_BYTES = 256 * 1024 * 1024
MAX_PROFILE_BYTES = 1024 * 1024
READ_CHUNK_BYTES = 65536


class RuntimeIdentityError(Exception):
    """The expected runtime identity could not be established."""


@dataclass(frozen=True)
class FileIdentity:
    sha256: str
    size: int
    device: int
    inode: int
    owner: int
    mode: int


def _check_directory(info, uid):
    # Root-owned sticky ancestors (for example /tmp) may contain private
    # manager directories. The sticky bit prevents other unprivileged users
    # from replacing a trusted owner's child. Every child is checked again.
    if not stat.S_ISDIR(info.st_mode) or info.st_uid not in (0, uid):
        raise RuntimeIdentityError("Untrusted directory owner or type")
    if info.st_mode & 0o022:
        if info.st_uid != 0 or not info.st_mode & stat.S_ISVTX:
            raise RuntimeIdentityError("Writable runtime ancestor")


@contextmanager
def _parent_directory(path, uid):
    """Walk the canonical path using directory descriptors, never symlinks."""
    if (not isinstance(path, str) or not path.startswith('/')
            or path.startswith('//') or path == '/' or '\0' in path
            or os.path.normpath(path) != path):
        raise RuntimeIdentityError("Absolute normalized file path required")
    parts = path.split('/')[1:]
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    directory = os.open('/', flags)
    try:
        _check_directory(os.fstat(directory), uid)
        for part in parts[:-1]:
            child = os.open(part, flags, dir_fd=directory)
            os.close(directory)
            directory = child
            _check_directory(os.fstat(directory), uid)
        yield directory, parts[-1]
    finally:
        os.close(directory)


def _check_file(info, uid, maximum, executable):
    if not stat.S_ISREG(info.st_mode) or info.st_uid not in (0, uid):
        raise RuntimeIdentityError("Untrusted runtime file owner or type")
    if info.st_nlink != 1 or info.st_mode & (0o022 | stat.S_ISUID | stat.S_ISGID):
        raise RuntimeIdentityError("Unsafe runtime file permissions or hard links")
    if not 0 < info.st_size <= maximum:
        raise RuntimeIdentityError("Runtime file size outside bounds")
    if executable and not info.st_mode & 0o111:
        raise RuntimeIdentityError("No executable permission bit")


def _fingerprint(info):
    # Access time is deliberately excluded: reading the file can update it.
    return (info.st_dev, info.st_ino, info.st_uid, info.st_gid, info.st_mode,
            info.st_nlink, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def verify_runtime_file(path, expected_sha256, *, executable=False):
    """Verify actual bounded file bytes against an operator-reviewed digest.

    This is a point-in-time observation by a non-root trusted manager. It
    does not establish effective worker access, ACL/mount isolation, runtime
    dependencies, version semantics or protection against a hostile same UID.
    The future launcher must prevent changes between this check and use.
    No file is executed and no content is returned or stored by this API.
    """
    uid = os.geteuid()
    if uid == 0:
        raise RuntimeIdentityError("Runtime check requires a non-root manager")
    if (not isinstance(expected_sha256, str)
            or re.fullmatch(r'[0-9a-f]{64}', expected_sha256) is None):
        raise RuntimeIdentityError("Expected lowercase SHA-256 digest")
    if type(executable) is not bool:
        raise RuntimeIdentityError("Invalid runtime file kind")
    maximum = MAX_EXECUTABLE_BYTES if executable else MAX_PROFILE_BYTES
    try:
        with _parent_directory(path, uid) as (directory, name):
            # Refuse special files before opening them. The descriptor check
            # then detects replacement of the directory entry during open.
            before = os.stat(name, dir_fd=directory, follow_symlinks=False)
            _check_file(before, uid, maximum, executable)
            flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC
            fd = os.open(name, flags, dir_fd=directory)
            try:
                opened = os.fstat(fd)
                _check_file(opened, uid, maximum, executable)
                if _fingerprint(opened) != _fingerprint(before):
                    raise RuntimeIdentityError("Runtime file changed during open")
                digest = hashlib.sha256()
                count = 0
                while True:
                    chunk = os.read(fd, min(READ_CHUNK_BYTES, maximum - count + 1))
                    if not chunk:
                        break
                    count += len(chunk)
                    if count > maximum:
                        raise RuntimeIdentityError("Runtime file exceeded size bound")
                    digest.update(chunk)
                after = os.fstat(fd)
                entry = os.stat(name, dir_fd=directory, follow_symlinks=False)
                if (count != opened.st_size or _fingerprint(after) != _fingerprint(opened)
                        or _fingerprint(entry) != _fingerprint(opened)):
                    raise RuntimeIdentityError("Runtime file changed during observation")
                if digest.hexdigest() != expected_sha256:
                    raise RuntimeIdentityError("Runtime file digest mismatch")
                return FileIdentity(digest.hexdigest(), count, opened.st_dev,
                                    opened.st_ino, opened.st_uid, stat.S_IMODE(opened.st_mode))
            finally:
                os.close(fd)
    except OSError:
        # Do not export arbitrary filenames or operating-system diagnostics.
        raise RuntimeIdentityError("Runtime file observation failed") from None
