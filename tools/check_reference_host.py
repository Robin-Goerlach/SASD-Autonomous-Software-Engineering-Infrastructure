"""Read-only Linux reference-host assessment; never authorize dispatch."""

import importlib.util
import json
import os
import platform
import shutil
import sqlite3
import sys
from pathlib import Path


MAX_MOUNTINFO_BYTES = 1024 * 1024
CGROUP_MOUNT = "/sys/fs/cgroup"


def _read_text(path, limit=4096):
    """Treat unreadable or oversized kernel observations as unknown."""
    try:
        with path.open("rb") as source:
            data = source.read(limit + 1)
        if len(data) > limit:
            return None
        return data.decode("utf-8").strip()
    except (OSError, UnicodeError):
        return None


def _mount_mode(mountinfo):
    """Inspect the conventional cgroup mount, not a guessed delegation path."""
    if mountinfo is None:
        return "UNKNOWN"
    modes = []
    for line in mountinfo.splitlines():
        before, separator, after = line.partition(" - ")
        if not separator:
            continue
        fields = before.split()
        filesystem = after.split()
        if len(fields) < 6 or len(filesystem) < 3 or fields[4] != CGROUP_MOUNT:
            continue
        if filesystem[0] != "cgroup2":
            modes.append("NOT_V2")
            continue
        # A mount can be read-only even when its underlying superblock is rw.
        mount_options = fields[5].split(",")
        super_options = filesystem[2].split(",")
        if "ro" in mount_options or "ro" in super_options:
            modes.append("READ_ONLY")
        elif "rw" in mount_options and "rw" in super_options:
            modes.append("READ_WRITE")
        else:
            modes.append("UNKNOWN")
    if len(modes) == 1:
        return modes[0]
    return "UNKNOWN" if modes else "NOT_FOUND"


def assess(proc=Path("/proc"), cgroup=Path(CGROUP_MOUNT)):
    """Collect facts without creating files, changing configuration or running tools.

    This is a preflight for a candidate systemd/cgroup-v2 backend. A different
    approved containment backend may have different prerequisites. The result
    never asserts that delegation, process isolation or provider login works.
    """
    linux = platform.system() == "Linux"
    uid = os.geteuid()
    pid_one = _read_text(proc / "1/comm") if linux else None
    mount_mode = _mount_mode(_read_text(proc / "self/mountinfo", MAX_MOUNTINFO_BYTES)) if linux else "UNKNOWN"
    controllers_text = _read_text(cgroup / "cgroup.controllers") if linux else None
    membership = _read_text(proc / "self/cgroup") if linux else None
    # Do not export the actual cgroup path, which may contain account names.
    unified_membership = None if membership is None else any(
        line.startswith("0::/") for line in membership.splitlines())
    controllers = None if controllers_text is None else sorted(set(controllers_text.split()))
    codex_found = shutil.which("codex") is not None
    systemd_run_found = shutil.which("systemd-run") is not None
    python_supported = sys.version_info >= (3, 10)
    venv_available = importlib.util.find_spec("venv") is not None
    zlib_available = importlib.util.find_spec("zlib") is not None
    blockers = []
    if not linux:
        blockers.append("LINUX_REQUIRED")
    if uid == 0:
        blockers.append("NON_ROOT_OPERATOR_REQUIRED")
    if not python_supported or not venv_available or not zlib_available:
        blockers.append("PYTHON_PREVIEW_PREREQUISITES_MISSING")
    if pid_one != "systemd" or not systemd_run_found:
        blockers.append("SYSTEMD_BACKEND_NOT_ESTABLISHED")
    if mount_mode != "READ_WRITE" or unified_membership is not True:
        blockers.append("CGROUP_V2_WRITE_PREREQUISITE_NOT_ESTABLISHED")
    if controllers is None or not {"cpu", "memory", "pids"}.issubset(controllers):
        blockers.append("RESOURCE_CONTROLLERS_NOT_ESTABLISHED")
    if not codex_found:
        blockers.append("CODEX_NOT_FOUND_ON_PATH")
    return {
        "report_version": 1,
        "candidate_backend": "systemd-cgroup-v2",
        "linux": linux,
        "architecture": platform.machine(),
        "kernel_release": platform.release(),
        "non_root": uid != 0,
        "python_version": platform.python_version(),
        "sqlite_version": sqlite3.sqlite_version,
        "venv_module_found": venv_available,
        "zlib_module_found": zlib_available,
        "pid1_is_systemd": None if pid_one is None else pid_one == "systemd",
        "systemd_run_on_path": systemd_run_found,
        "cgroup_mount_mode": mount_mode,
        "cgroup_v2_membership": unified_membership,
        "cgroup_controllers": controllers,
        "codex_on_path": codex_found,
        "candidate_backend_blockers": blockers,
        "containment_verified": False,
        "codex_interface_verified": False,
        "dispatch_enabled": False,
    }


def main():
    # No subprocess invocation, PATH export, login or provider interaction.
    print(json.dumps(assess(), ensure_ascii=True, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
