#!/usr/bin/python3 -I
"""Provision project development tools independently of the ASEI runtime."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import platform
import pwd
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import xml.etree.ElementTree as ET


PREFIX = Path("/opt/sasd")
SYSTEM_PATH = "/usr/sbin:/usr/bin:/sbin:/bin"
SLOTS = ("current", "previous", "candidate", "legacy")
JAVA = ("temurin", "corretto", "oracle", "openjdk")
SERVERS = ("tomcat", "apache")
SOURCE = ("gcc", "llvm", "python", "perl", "cobol", "php", "assembler", "apache")
TOOLS = (*JAVA, *SOURCE, "tomcat", "dotnet", "nodejs")
VERSION = re.compile(r"[0-9][A-Za-z0-9._+-]{0,79}\Z")
RECEIPT = ".asei-toolchain.json"

# A group contains alternatives for the same capability, in preference order.
COMMON = "ca-certificates curl tar gzip make cmake git rsync binutils gcc clang perl pkg-config"
PACKAGES = {
    "apt": """
        xz-utils g++ gfortran gobjc gobjc++ libgnustep-base-dev gnucobol nasm yasm
        default-jdk php-cli python3 python3-venv python3-pip nodejs npm
        sqlite3 libsqlite3-dev ninja-build meson autoconf automake libtool
        gdb lldb valgrind strace openssh-client ansible dotnet-sdk-10.0
    """,
    "dnf": """
        xz gcc-c++ gcc-gfortran gcc-objc gcc-objc++ gnustep-base-devel gnucobol nasm yasm
        java-21-openjdk-devel|java-17-openjdk-devel php-cli python3 python3-pip
        nodejs npm sqlite sqlite-devel ninja-build meson autoconf automake libtool
        gdb lldb valgrind strace openssh-clients ansible-core dotnet-sdk-10.0
    """,
    "zypper": """
        xz gcc-c++ gcc-fortran gcc-objc gnustep-base-devel gnucobol nasm yasm
        java-21-openjdk-devel|java-17-openjdk-devel php8-cli|php8 python3
        python3-pip|python313-pip|python312-pip|python311-pip|python39-pip
        nodejs|nodejs24|nodejs22|nodejs20 npm|npm24|npm22|npm20
        sqlite3 sqlite3-devel ninja meson autoconf automake libtool
        gdb lldb valgrind strace openssh-clients|openssh ansible|ansible-core dotnet-sdk-10.0
    """,
}
WEB = {
    "apt": "apache2 php-fpm libapache2-mod-php tomcat10|tomcat9",
    "dnf": "httpd php-fpm php tomcat",
    "zypper": "apache2 php8-fpm apache2-mod_php8 tomcat10|tomcat9|tomcat",
}
BUILD = {
    "apt": """
        bison flex texinfo libgmp-dev libmpfr-dev libmpc-dev libssl-dev libz-dev|zlib1g-dev
        libbz2-dev liblzma-dev libffi-dev libreadline-dev libncurses-dev libgdbm-dev
        libexpat1-dev libxml2-dev libdb-dev libonig-dev libapr1-dev libaprutil1-dev libpcre2-dev
    """,
    "dnf": """
        bison flex texinfo gmp-devel mpfr-devel libmpc-devel openssl-devel zlib-devel|zlib-ng-compat-devel
        bzip2-devel xz-devel libffi-devel readline-devel ncurses-devel gdbm-devel
        expat-devel libxml2-devel libdb-devel oniguruma-devel apr-devel apr-util-devel pcre2-devel
    """,
    "zypper": """
        bison flex texinfo gmp-devel mpfr-devel mpc-devel libopenssl-devel zlib-devel
        libbz2-devel|bzip2-devel xz-devel libffi-devel readline-devel ncurses-devel gdbm-devel
        libexpat-devel|expat-devel libxml2-devel libdb-4_8-devel|libdb-6_2-devel
        oniguruma-devel libapr1-devel libapr-util1-devel|libaprutil1-devel pcre2-devel
    """,
}
DOTNET_DEPS = {
    "apt": """
        libc6 libgcc-s1 libstdc++6 zlib1g tzdata libgssapi-krb5-2 libssl3t64|libssl3
        libicu78|libicu76|libicu74|libicu72|libicu70
    """,
    "dnf": "glibc libgcc libstdc++ zlib|zlib-ng-compat tzdata krb5-libs openssl-libs libicu",
    "zypper": """
        glibc libgcc_s1 libstdc++6 libz1 timezone krb5 libopenssl3
        libicu|libicu78|libicu77|libicu76|libicu75|libicu74|libicu73|libicu72|libicu71|libicu70|libicu69|libicu67|libicu65
    """,
}
DISTROS = {
    "debian": "apt", "ubuntu": "apt", "rocky": "dnf", "almalinux": "dnf",
    "opensuse": "zypper", "opensuse-leap": "zypper", "opensuse-tumbleweed": "zypper",
    "opensuse-slowroll": "zypper",
}


def run(args, *, capture=False, **kwargs):
    env = {"PATH": SYSTEM_PATH, "LC_ALL": "C", **kwargs.pop("env", {})}
    return subprocess.run(
        [str(arg) for arg in args], check=True, text=True, capture_output=capture,
        env=env, **kwargs,
    )


def distribution():
    with Path("/etc/os-release").open() as source:
        values = dict(line.rstrip().split("=", 1) for line in source
                      if "=" in line and not line.startswith("#"))
    distro = shlex.split(values.get("ID", ""))[0] if values.get("ID") else ""
    if distro not in DISTROS:
        raise ValueError(f"Unsupported distribution ID: {distro!r}")
    return distro, DISTROS[distro]


def groups(text):
    return [tuple(group.split("|")) for group in text.split()]


def available_rpm_packages(names):
    # Check installed packages too, including packages from repos that are now disabled.
    installed = run(["rpm", "-qa", "--qf", "%{NAME}\n"], capture=True)
    return set(installed.stdout.splitlines()) & set(names)


def available_packages(manager, names):
    if manager == "apt":
        result = run(["apt-cache", "policy", *names], capture=True)
        return set(re.findall(r"^([^\s:]+)(?::[^\s:]+)?:\n\s+Installed:[^\n]*\n"
                              r"\s+Candidate: (?!\(none\)$)\S+", result.stdout, re.M))
    if manager == "dnf":
        installed = available_rpm_packages(names)
        remaining = [name for name in names if name not in installed]
        if not remaining:
            return installed
        result = run(["dnf", "-q", "repoquery", "--queryformat", "%{name}", *remaining],
                     capture=True)
        return installed | set(result.stdout.splitlines())

    # Zypper writes structured results for search, including installed matches.
    try:
        result = run(["zypper", "--non-interactive", "--xmlout", "search", "--match-exact",
                      "--type", "package", *names], capture=True)
    except subprocess.CalledProcessError as error:
        if error.returncode == 104:  # no matching package
            return set()
        raise
    root = ET.fromstring(result.stdout)
    return {item.attrib["name"] for item in root.iter("solvable") if "name" in item.attrib}


def packages(args):
    distro, manager = distribution()
    config = [COMMON, PACKAGES[manager]]
    if args.web:
        config.append(WEB[manager])
    if args.build_deps:
        config.append(BUILD[manager])
    if args.dotnet_deps:
        config.append(DOTNET_DEPS[manager])
    package_groups = list(dict.fromkeys(groups(" ".join(config))))
    print(f"{distro}: {manager}", flush=True)
    if args.plan:
        print("Package candidates (| means alternative):")
        print(" ".join("|".join(group) for group in package_groups))
        return 0

    require_root()
    if manager == "apt":
        run(["apt-get", "update"])
    elif manager == "zypper":
        run(["zypper", "--non-interactive", "refresh"])

    names = list(dict.fromkeys(name for group in package_groups for name in group))
    available = available_packages(manager, names)
    selected, missing = [], []
    for group in package_groups:
        package = next((name for name in group if name in available), None)
        if package is None:
            missing.append("|".join(group))
        else:
            selected.append(package)
    if missing:
        print("Unavailable from configured repositories: " + ", ".join(missing),
              file=sys.stderr, flush=True)
    if not selected:
        raise ValueError("No packages could be resolved")
    args_by_manager = {
        "apt": ["apt-get", "-y", "install"],
        "dnf": ["dnf", "-y", "install"],
        "zypper": ["zypper", "--non-interactive", "install"],
    }
    env = {"DEBIAN_FRONTEND": "noninteractive"} if manager == "apt" else {}
    run([*args_by_manager[manager], *dict.fromkeys(selected)], env=env)
    print("Package installation complete." if not missing else "Available packages installed.")
    return 2 if missing else 0


def require_root():
    if os.geteuid() != 0:
        raise ValueError("Run this operation explicitly with sudo or as root")


def managed_directory(path):
    path.mkdir(mode=0o755, exist_ok=True)
    meta = path.lstat()
    if (not stat.S_ISDIR(meta.st_mode) or meta.st_uid != os.geteuid()
            or meta.st_mode & 0o022):
        raise ValueError(f"Expected a real, administrator-controlled directory: {path}")
    return path


@contextmanager
def installation_lock(tool, *, create=False):
    # The lock covers publication, receipt checks and slot updates across all invocations.
    for path in (PREFIX.parent, PREFIX):
        if not create and not path.exists():
            raise ValueError(f"Directory does not exist: {path}")
        managed_directory(path)
    fd = os.open(PREFIX, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        parts = ("toolchains", "java", tool) if tool in JAVA else (
            "servers" if tool in SERVERS else "toolchains", tool,
        )
        namespace = PREFIX
        for part in parts:
            namespace /= part
            if not create and not namespace.exists():
                raise ValueError(f"Directory does not exist: {namespace}")
            managed_directory(namespace)
        yield namespace
    finally:
        os.close(fd)


def version_path(tool, version, *, selection=False):
    if tool in JAVA:
        if selection:
            major, sep, version = version.partition("/")
            if not sep or major != java_major(version):
                raise ValueError("Use a Java version in MAJOR/BUILD form")
        return Path(java_major(version)) / checked_version(version)
    return Path(checked_version(version))


def checked_version(value):
    if not VERSION.fullmatch(value):
        raise ValueError(f"Invalid concrete version: {value!r}")
    return value


def java_major(version):
    checked_version(version)
    match = re.match(r"(?:1\.([0-9]+)\.|([0-9]+)(?:[.u+-]|$))", version)
    if not match:
        raise ValueError(f"Invalid Java release: {version}")
    return match[1] or match[2]


def curl(url, dest, *, headers=False):
    if not url.startswith("https://"):
        raise ValueError(f"Expected an HTTPS URL: {url}")
    # Preserve only explicit network settings, including a corporate CA if configured.
    env = {name: os.environ[name] for name in (
        "https_proxy", "HTTPS_PROXY", "no_proxy", "NO_PROXY", "SSL_CERT_FILE",
        "SSL_CERT_DIR", "CURL_CA_BUNDLE",
    ) if name in os.environ}
    method = ["--head"] if headers else []
    result = run(["curl", "--disable", "--fail", "--silent", "--show-error", "--location", *method,
                  "--proto", "=https", "--proto-redir", "=https", "--connect-timeout", "20",
                  "--retry", "2", "--output", dest, "--write-out", "%{url_effective}", "--", url],
                 capture=True, env=env)
    return result.stdout


def text_download(url, work):
    path = work / "metadata"
    curl(url, path)
    return path.read_text(encoding="utf-8")


def dotnet_asset(request, work, arch):
    request = request or "10"
    match = re.fullmatch(r"(8|10)(?:\.0(?:\.[0-9]+)?)?", request)
    if not match:
        raise ValueError("Choose .NET 10, .NET 8 or an exact SDK version in either channel")
    metadata_url = (
        f"https://dotnetcli.blob.core.windows.net/dotnet/release-metadata/{match[1]}.0/releases.json"
    )
    data = json.loads(text_download(metadata_url, work))
    version = request if request.count(".") == 2 else data["latest-sdk"]
    for release in data["releases"]:
        for sdk in release["sdks"]:
            if sdk["version"] == version:
                for asset in sdk["files"]:
                    if asset["rid"] == f"linux-{arch}" and asset["url"].endswith(".tar.gz"):
                        return version, asset["url"], asset["hash"]
    raise ValueError(f"Microsoft SDK release not found: {version} (linux-{arch})")


def java_asset(tool, major, work, arch):
    if major not in ("8", "11", "17", "21", "25"):
        raise ValueError("Choose Java 8, 11, 17, 21 or 25")
    if tool == "temurin":
        api = f"https://api.adoptium.net/v3/assets/latest/{major}/hotspot"
        query = f"architecture={arch}&image_type=jdk&os=linux&vendor=eclipse"
        release, = json.loads(text_download(f"{api}?{query}", work))
        asset = release["binary"]["package"]
        version = release["version"]["openjdk_version"].removeprefix("1.")
        return version, asset["link"], asset["checksum"]

    arch = "aarch64" if arch == "aarch64" else "x64"
    name = f"amazon-corretto-{major}-{arch}-linux-jdk.tar.gz"
    host = "https://corretto.aws/downloads"
    digest = text_download(f"{host}/latest_sha256/{name}", work).split()[0]
    # The effective URL identifies the immutable build. A release switch between
    # the two requests fails digest verification and can be retried.
    url = curl(f"{host}/latest/{name}", work / "headers", headers=True)
    match = re.search(r"/downloads/resources/([^/]+)/", url)
    if not match:
        raise ValueError("Corretto download did not identify a concrete build")
    return match[1], url, digest


def source_url(tool, version):
    if tool == "gcc":
        return f"https://ftp.gnu.org/gnu/gcc/gcc-{version}/gcc-{version}.tar.xz"
    if tool == "llvm":
        return (f"https://github.com/llvm/llvm-project/releases/download/llvmorg-{version}/"
                f"llvm-project-{version}.src.tar.xz")
    if tool == "python":
        return f"https://www.python.org/ftp/python/{version}/Python-{version}.tar.xz"
    if tool == "perl":
        return f"https://www.cpan.org/src/5.0/perl-{version}.tar.xz"
    if tool == "cobol":
        return f"https://ftp.gnu.org/gnu/gnucobol/gnucobol-{version}.tar.xz"
    if tool == "php":
        return f"https://www.php.net/distributions/php-{version}.tar.xz"
    if tool == "assembler":
        return f"https://www.nasm.us/pub/nasm/releasebuilds/{version}/nasm-{version}.tar.xz"
    return f"https://downloads.apache.org/httpd/httpd-{version}.tar.gz"


def resolve_asset(args, work):
    tool, version = args.tool, args.version
    arch = {"x86_64": "x64", "aarch64": "arm64"}.get(platform.machine())
    if args.url or args.archive:
        return checked_version(version or ""), args.url, args.digest
    if tool == "dotnet" and arch:
        return dotnet_asset(version, work, arch)
    if tool in ("temurin", "corretto") and arch:
        return java_asset(tool, version, work, "aarch64" if arch == "arm64" else arch)
    if tool == "nodejs" and arch:
        version = checked_version(version or "")
        directory = f"https://nodejs.org/dist/v{version}"
        file = f"node-v{version}-linux-{arch}.tar.xz"
        manifest = text_download(f"{directory}/SHASUMS256.txt", work)
        for line in manifest.splitlines():
            digest, name = line.split(maxsplit=1)
            if name == file:
                return version, f"{directory}/{file}", digest
        raise ValueError(f"Node.js release does not provide {file}")
    if tool in SOURCE or tool == "tomcat":
        version = checked_version(version or "")
        if tool == "tomcat":
            major = version.split(".")[0]
            url = (f"https://downloads.apache.org/tomcat/tomcat-{major}/v{version}/bin/"
                   f"apache-tomcat-{version}.tar.gz")
            checksum = args.digest or text_download(f"{url}.sha512", work).split()[0]
            return version, url, checksum
        else:
            url = source_url(tool, version)
        return version, url, args.digest
    raise ValueError("Provide a verified --archive for this tool or architecture")


def digest_algorithm(value):
    algorithm = {64: "sha256", 128: "sha512"}.get(len(value or ""))
    if not algorithm or not re.fullmatch("[0-9a-fA-F]+", value):
        raise ValueError("Expected a complete SHA-256 or SHA-512 hex digest")
    return algorithm


def verify_digest(path, expected):
    algorithm = digest_algorithm(expected)
    digest = hashlib.new(algorithm)
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != expected.lower():
        raise ValueError(f"{algorithm.upper()} mismatch. Check the release and retry.")


def unpack(archive, directory, *, strip_top):
    directory.mkdir()
    with tarfile.open(archive, "r:*") as source:
        # The data filter rejects traversal, unsafe links and special files. It
        # also strips POSIX ownership and unsafe permission bits from archives.
        source.extractall(directory, filter="data")
    if not strip_top:
        return directory
    entries = list(directory.iterdir())
    if len(entries) != 1 or entries[0].is_symlink() or not entries[0].is_dir():
        raise ValueError("Expected an archive containing one top-level directory")
    return entries[0]


def verify_tree(directory):
    # After removing the top directory, a relative archive link must still
    # stay inside the tree that will be moved into the final namespace.
    for child in directory.rglob("*"):
        mode = child.lstat().st_mode
        if stat.S_ISLNK(mode):
            if (Path(os.readlink(child)).is_absolute()
                    or not child.resolve().is_relative_to(directory)):
                raise ValueError(f"Link leaves its version directory: {child}")
        elif not (stat.S_ISDIR(mode) or stat.S_ISREG(mode)) or mode & 0o7022:
            raise ValueError(f"Unexpected file type or permissions: {child}")


def build_source(tool, source, destination, work, user, jobs):
    # Install into DESTDIR using the final compiled-in prefix. Only the
    # administrator can publish the staged files from this isolated directory.
    stage = work / "stage"
    build = work / "build"
    stage.mkdir()
    build.mkdir()
    home = work / "home"
    home.mkdir()
    for path in (work, *work.rglob("*")):
        os.chown(path, user.pw_uid, user.pw_gid, follow_symlinks=False)

    def build_run(*command, cwd=source, **env):
        run(["runuser", "-u", user.pw_name, "--", "/usr/bin/env", "-i",
             f"PATH={SYSTEM_PATH}", f"HOME={home}", "LC_ALL=C",
             *(f"{name}={value}" for name, value in env.items()), *command], cwd=cwd)

    install_dir = f"DESTDIR={stage}"
    prefix = f"--prefix={destination}"
    if tool == "llvm":
        build_run("cmake", "-S", source / "llvm", "-B", build, "-G", "Ninja",
                  f"-DCMAKE_INSTALL_PREFIX={destination}", "-DCMAKE_BUILD_TYPE=Release",
                  "-DLLVM_ENABLE_PROJECTS=clang;lld", "-DLLVM_INCLUDE_TESTS=OFF")
        build_run("cmake", "--build", build, "--parallel", jobs)
        build_run("cmake", "--install", build, DESTDIR=stage)
    else:
        build_dir = source
        if tool == "gcc":
            build_dir = build
            build_run(source / "configure", prefix, "--disable-multilib",
                      "--enable-languages=c,c++,objc,obj-c++,fortran", cwd=build_dir)
        elif tool == "perl":
            # The system Perl remains the only interpreter under /usr/bin.
            build_run("sh", "Configure", "-des", f"-Dprefix={destination}",
                      "-Uinstallusrbinperl")
        else:
            options = {
                "python": ("--with-ensurepip=install",),
                "php": ("--enable-fpm", "--with-openssl", "--with-zlib",
                        "--with-sqlite3", "--with-pdo-sqlite"),
                "apache": ("--enable-ssl", "--with-apr", "--with-apr-util"),
            }
            env = {"LDFLAGS": f"-Wl,-rpath,{destination}/lib"} if tool == "cobol" else {}
            build_run(source / "configure", prefix, *options.get(tool, ()), **env)
        build_run("make", "-j", jobs, cwd=build_dir)
        build_run("make", "install", install_dir, cwd=build_dir)
    output = stage / destination.relative_to("/")
    if not output.is_dir() or output.resolve() != output:
        raise ValueError(f"Build did not create its expected staging tree: {output}")
    return output


ENTRY_POINTS = {
    "gcc": ("bin/gcc", "bin/g++", "bin/gfortran"),
    "llvm": ("bin/clang", "bin/clang++"),
    "python": ("bin/python3",),
    "perl": ("bin/perl",),
    "cobol": ("bin/cobc",),
    "php": ("bin/php", "sbin/php-fpm"),
    "assembler": ("bin/nasm",),
    "apache": ("bin/httpd",),
    "tomcat": ("bin/catalina.sh",),
    "nodejs": ("bin/node", "bin/npm"),
    "dotnet": ("dotnet",),
    **{tool: ("bin/java", "bin/javac") for tool in JAVA},
}


def verify_layout(directory, tool):
    verify_tree(directory)
    for name in ENTRY_POINTS[tool]:
        path = directory / name
        if not path.is_file() or not os.access(path, os.X_OK):
            raise ValueError(f"Expected an executable file: {path}")


def manifest_at(namespace, relative, tool):
    parent = namespace
    for part in relative.parts:
        parent /= part
        if not parent.is_dir():
            raise ValueError(f"Version directory does not exist: {parent}")
        managed_directory(parent)
    path = parent / RECEIPT
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a version installed by this script: {parent}")
    record = json.loads(path.read_text(encoding="utf-8"))
    if record.get("tool") != tool or record.get("target") != str(relative):
        raise ValueError(f"Version receipt does not match: {parent}")
    return record


def set_link(namespace, tool, slot, target):
    manifest_at(namespace, target, tool)
    verify_layout(namespace / target, tool)
    link = namespace / slot
    if link.is_symlink():
        old = os.readlink(link)
        if old == str(target):
            return
        if slot == "current":
            previous = version_path(tool, old, selection=True)
            set_link(namespace, tool, "previous", previous)
    elif link.exists():
        raise ValueError(f"Refusing to overwrite a real file or directory: {link}")

    # The temporary symlink lives on the same filesystem so rename is atomic.
    with tempfile.TemporaryDirectory(prefix=".link-", dir=namespace) as directory:
        temporary = Path(directory) / slot
        temporary.symlink_to(target)
        temporary.replace(link)
    print(f"{link} -> {target}")


def install(args):
    require_root()
    if not hasattr(tarfile, "data_filter"):
        raise ValueError("Archive installation requires Python with tarfile.data_filter (update python3)")
    tool = args.tool
    manual = bool(args.archive or args.url)
    if tool == "oracle" and not args.archive:
        raise ValueError("Supply a separately obtained Oracle JDK archive you are licensed to use")
    if args.digest:
        digest_algorithm(args.digest)
        if not (manual or tool in SOURCE or tool == "tomcat"):
            raise ValueError("This download uses the publisher's manifest checksum")
    elif manual or tool in SOURCE:
        raise ValueError("Supply the publisher's --digest before installing this artifact")
    build = tool in SOURCE and not args.binary
    if args.binary and not (manual and tool in SOURCE):
        raise ValueError("--binary requires a prebuilt --archive or --url for a source tool")
    if build:
        username = args.build_user or os.environ.get("SUDO_USER")
        if not username:
            raise ValueError("Pass --build-user with an unprivileged account for source builds")
        user = pwd.getpwnam(username)
        if user.pw_uid == 0:
            raise ValueError("Source builds require an unprivileged account")
    elif args.build_user:
        raise ValueError("--build-user is only used for source builds")

    with installation_lock(tool, create=True) as namespace:
        with tempfile.TemporaryDirectory(prefix=".install-", dir=namespace) as directory:
            work = Path(directory)
            version, url, digest = resolve_asset(args, work)
            digest_algorithm(digest)
            relative = version_path(tool, version)
            destination = namespace / relative
            if len(relative.parts) > 1:
                managed_directory(destination.parent)
            source_id = url if url else f"local:{Path(args.archive).name}"
            if destination.exists() or destination.is_symlink():
                installed = manifest_at(namespace, relative, tool)
                if (installed["digest"] != digest.lower() or installed["source"] != source_id
                        or installed["source_build"] != build):
                    raise ValueError(f"A different artifact already occupies {destination}")
                verify_layout(destination, tool)
                print(f"Already installed: {destination}")
            else:
                archive = work / "archive"
                if args.archive:
                    if not Path(args.archive).is_file():
                        raise ValueError("Local archive must be a regular file")
                    shutil.copyfile(args.archive, archive)
                else:
                    curl(url, archive)
                verify_digest(archive, digest)
                contents = unpack(archive, work / "unpacked", strip_top=tool != "dotnet")
                if build:
                    verify_tree(contents)
                    licenses = work / "licenses"
                    licenses.mkdir()
                    for path in contents.iterdir():
                        if (path.name.startswith(("COPYING", "LICENSE", "LICENCE", "NOTICE", "ARTISTIC"))
                                and path.is_file() and not path.is_symlink()):
                            shutil.copyfile(path, licenses / path.name)
                    with tempfile.TemporaryDirectory(prefix="asei-build-", dir="/var/tmp") as tmp:
                        # Some distributions expose /var/tmp via a symlink.
                        build_work = Path(tmp).resolve()
                        build_input = build_work / "source"
                        shutil.move(contents, build_input)
                        output = build_source(tool, build_input, destination, build_work, user, args.jobs)
                        verify_layout(output, tool)
                        contents = work / "built"
                        shutil.copytree(output, contents, symlinks=True)
                    if any(licenses.iterdir()):
                        licenses.rename(contents / ".asei-licenses")
                verify_layout(contents, tool)
                receipt = {
                    "tool": tool, "target": str(relative), "source": source_id,
                    "digest": digest.lower(), "source_build": build,
                }
                with (contents / RECEIPT).open("x", encoding="utf-8") as file:
                    json.dump(receipt, file, indent=2)
                    file.write("\n")
                # Publish only a complete tree, on the same filesystem.
                contents.chmod(0o755)
                contents.rename(destination)
                print(f"Installed: {destination}")
            if args.link:
                set_link(namespace, tool, args.link, relative)
    return 0


def select(args):
    require_root()
    relative = version_path(args.tool, args.version, selection=True)
    with installation_lock(args.tool) as namespace:
        set_link(namespace, args.tool, args.slot, relative)
    return 0


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least one")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    pkg = commands.add_parser("packages", help="preview or install distribution packages")
    pkg.add_argument("--plan", action="store_true", help="display package candidates without changes")
    pkg.add_argument("--web", action="store_true", help="include Apache, PHP-FPM and Tomcat packages")
    pkg.add_argument("--build-deps", action="store_true", help="include source build dependencies")
    pkg.add_argument("--dotnet-deps", action="store_true", help="include .NET archive runtime dependencies")
    pkg.set_defaults(handler=packages)

    add = commands.add_parser("install", help="install one side-by-side version under /opt/sasd")
    add.add_argument("tool", choices=TOOLS)
    add.add_argument("version", nargs="?", help=".NET defaults to channel 10")
    origin = add.add_mutually_exclusive_group()
    origin.add_argument("--url", help="explicit HTTPS tar archive URL")
    origin.add_argument("--archive", help="local tar archive")
    add.add_argument("--digest", help="publisher SHA-256 or SHA-512 in hexadecimal")
    add.add_argument("--binary", action="store_true", help="explicit archive is prebuilt")
    add.add_argument("--build-user", help="unprivileged account for source builds (default SUDO_USER)")
    add.add_argument("--jobs", type=positive_int, default=2, help="parallel source build jobs")
    add.add_argument("--link", choices=SLOTS, help="select the installed version for this slot")
    add.set_defaults(handler=install)

    link = commands.add_parser("link", help="choose a version already installed by this script")
    link.add_argument("tool", choices=TOOLS)
    link.add_argument("slot", choices=SLOTS)
    link.add_argument("version", help="exact version, or MAJOR/BUILD for Java")
    link.set_defaults(handler=select)

    args = parser.parse_args()
    try:
        return args.handler(args)
    except subprocess.CalledProcessError as error:
        print(f"Failed ({error.returncode}): {shlex.join(map(str, error.cmd))}", file=sys.stderr)
        if error.stderr:
            print(error.stderr.rstrip(), file=sys.stderr)
    except (OSError, ValueError, LookupError, TypeError, RuntimeError, tarfile.TarError,
            ET.ParseError) as error:
        print(f"Error: {error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
