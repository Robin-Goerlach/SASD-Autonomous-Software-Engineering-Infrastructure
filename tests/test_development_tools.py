"""Regression tests for package selection and safe side-by-side installation."""

import argparse
import hashlib
import importlib.util
import io
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "tools/install_development_tools.py"
SPEC = importlib.util.spec_from_file_location("install_development_tools", SCRIPT)
installer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(installer)


class PackageTests(unittest.TestCase):
    def test_apt_ignores_names_without_candidates(self):
        stdout = "gcc:\n  Installed: (none)\n  Candidate: 12.2\nunavailable:\n  Installed: (none)\n  Candidate: (none)\n"
        with patch.object(installer, "run", return_value=subprocess.CompletedProcess([], 0, stdout)):
            self.assertEqual(installer.available_packages("apt", ["gcc", "unavailable"]), {"gcc"})

    def test_dnf_combines_installed_packages_and_available_packages(self):
        installed = subprocess.CompletedProcess([], 0, "gcc\n")
        available = subprocess.CompletedProcess([], 0, "clang\n")
        with patch.object(installer, "run", side_effect=[installed, available]) as run:
            self.assertEqual(installer.available_packages("dnf", ["gcc", "clang"]), {"gcc", "clang"})
            self.assertIn("repoquery", run.call_args.args[0])
            self.assertEqual(run.call_args.args[0][-1], "clang")

    def test_zypper_reads_exact_names_from_xml(self):
        available = subprocess.CompletedProcess(
            [], 0, '<stream><solvable-list><solvable name="gcc-fortran"/></solvable-list></stream>'
        )
        with patch.object(installer, "run", return_value=available) as run:
            self.assertEqual(installer.available_packages("zypper", ["gcc", "gcc-fortran"]),
                             {"gcc-fortran"})
            self.assertIn("search", run.call_args.args[0])

    def test_zypper_no_matches_are_reported_as_missing_packages(self):
        missing = subprocess.CalledProcessError(104, ["zypper", "search"])
        with patch.object(installer, "run", side_effect=missing):
            self.assertEqual(installer.available_packages("zypper", ["gcc"]), set())

    def test_available_packages_install_even_when_a_group_is_missing(self):
        args = argparse.Namespace(plan=False, web=False, build_deps=False, dotnet_deps=False)
        with patch.object(installer, "distribution", return_value=("almalinux", "dnf")), \
             patch.object(installer, "available_packages", return_value={"gcc", "java-17-openjdk-devel"}), \
             patch.object(installer, "require_root"), \
             patch.object(installer, "run") as run, \
             patch("sys.stderr", new_callable=io.StringIO) as stderr, \
             patch("sys.stdout", new_callable=io.StringIO):
            self.assertEqual(installer.packages(args), 2)
            self.assertIn("gnucobol", stderr.getvalue())
            run.assert_called_once_with(["dnf", "-y", "install", "gcc", "java-17-openjdk-devel"], env={})


@unittest.skipUnless(hasattr(tarfile, "data_filter"), "safe tar filter needed for installs")
class ArchiveTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.prefix = self.root / "sasd"
        for name, value in (("PREFIX", self.prefix), ("require_root", lambda: None)):
            test_patch = patch.object(installer, name, value)
            test_patch.start()
            self.addCleanup(test_patch.stop)
        self.dotnet = self.prefix / "toolchains/dotnet"

    def create_archive(self, name, members, *, content=b"#!/bin/sh\nexit 0\n"):
        archive = self.root / name
        with tarfile.open(archive, "w:gz") as tar:
            for name in members:
                entry = tarfile.TarInfo(name)
                entry.mode = 0o755
                entry.size = len(content)
                tar.addfile(entry, io.BytesIO(content))
        return archive, hashlib.sha256(archive.read_bytes()).hexdigest()

    def install(self, tool, version, archive, digest, link=None):
        args = argparse.Namespace(
            tool=tool, version=version, archive=archive, url=None, digest=digest,
            binary=False, build_user=None, jobs=2, link=link,
        )
        with patch("sys.stdout", new_callable=io.StringIO):
            return installer.install(args)

    def test_parallel_install_and_explicit_current_switch(self):
        first, first_digest = self.create_archive("old.tgz", ["dotnet"])
        second, second_digest = self.create_archive("new.tgz", ["dotnet"])
        self.assertEqual(self.install("dotnet", "8.0.428", first, first_digest, "current"), 0)
        self.assertEqual(self.install("dotnet", "10.0.405", second, second_digest, "candidate"), 0)
        self.assertEqual(self.install("dotnet", "10.0.405", second, second_digest, "candidate"), 0)
        self.assertEqual(os.readlink(self.dotnet / "current"), "8.0.428")
        with patch("sys.stdout", new_callable=io.StringIO):
            installer.select(argparse.Namespace(tool="dotnet", slot="current", version="10.0.405"))
        self.assertEqual(os.readlink(self.dotnet / "current"), "10.0.405")
        self.assertEqual(os.readlink(self.dotnet / "previous"), "8.0.428")

    def test_checksum_failure_preserves_working_current(self):
        archive, digest = self.create_archive("dotnet.tgz", ["dotnet"])
        self.install("dotnet", "10.0.405", archive, digest, "current")
        with self.assertRaisesRegex(ValueError, "SHA256 mismatch"):
            self.install("dotnet", "10.0.406", archive, "0" * 64, "current")
        self.assertEqual(os.readlink(self.dotnet / "current"), "10.0.405")
        self.assertFalse((self.dotnet / "10.0.406").exists())
        self.assertFalse(list(self.dotnet.glob(".install-*")))

    def test_existing_version_is_immutable(self):
        first, first_digest = self.create_archive("old.tgz", ["dotnet"])
        second, second_digest = self.create_archive("new.tgz", ["dotnet"], content=b"new contents")
        self.install("dotnet", "10.0.405", first, first_digest)
        with self.assertRaisesRegex(ValueError, "different artifact"):
            self.install("dotnet", "10.0.405", second, second_digest, "current")
        self.assertFalse((self.dotnet / "current").is_symlink())

    def test_path_escape_from_archive_never_publishes(self):
        archive, digest = self.create_archive("escape.tgz", ["../escape"])
        with self.assertRaises(tarfile.FilterError):
            self.install("dotnet", "10.0.405", archive, digest, "current")
        self.assertFalse((self.dotnet / "10.0.405").exists())
        self.assertFalse((self.dotnet / "escape").exists())

    def test_java_vendors_and_majors_have_independent_paths(self):
        archive, digest = self.create_archive("java.tgz", ["jdk/bin/java", "jdk/bin/javac"])
        self.install("temurin", "21.0.13+2", archive, digest, "current")
        self.install("corretto", "21.0.13.1.2", archive, digest, "candidate")
        self.install("oracle", "1.8.0_251", archive, digest, "legacy")
        base = self.prefix / "toolchains/java"
        self.assertEqual(os.readlink(base / "temurin/current"), "21/21.0.13+2")
        self.assertEqual(os.readlink(base / "corretto/candidate"), "21/21.0.13.1.2")
        self.assertEqual(os.readlink(base / "oracle/legacy"), "8/1.8.0_251")

    def test_regular_slot_file_is_preserved(self):
        archive, digest = self.create_archive("dotnet.tgz", ["dotnet"])
        self.install("dotnet", "10.0.405", archive, digest)
        (self.dotnet / "current").write_text("admin-managed", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Refusing to overwrite"):
            self.install("dotnet", "10.0.405", archive, digest, "current")
        self.assertEqual((self.dotnet / "current").read_text(encoding="utf-8"), "admin-managed")
