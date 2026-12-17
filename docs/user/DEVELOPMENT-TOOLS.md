# Install project development tools on Linux

[Deutsch](DEVELOPMENT-TOOLS.de.md) · [ASEI user manual](USER-MANUAL.md)

Run these commands from a trusted checkout on the designated development machine. The installer uses the distribution's package manager and can add individual versions under `/opt/sasd`. The [ASEI management preview](USER-MANUAL.md#4-install-asei) has its own installation procedure and Python interpreter.

## 1. Install distribution packages

The script needs system Python 3.9 or later. On a minimal system without Python, install `python3` through APT, DNF or Zypper first. Use an updated Python package that provides `tarfile.data_filter` for installs from archives.

```bash
./tools/install_development_tools.py packages --plan --web --build-deps --dotnet-deps
sudo ./tools/install_development_tools.py packages --build-deps --dotnet-deps
```

| System | Package manager |
| --- | --- |
| Debian, Ubuntu | APT |
| Rocky Linux, AlmaLinux | DNF |
| openSUSE Leap, Tumbleweed, Slowroll | Zypper |

The package list includes GCC and Clang, GNU Fortran and Objective-C, GnuCOBOL, assemblers, the distribution's OpenJDK, PHP CLI, Perl, Python, Node.js/npm, SQLite, .NET 10 where available, and common build and debugging tools. `--build-deps` adds headers and tools for source builds. `--dotnet-deps` adds system libraries for an SDK installed from an archive. Opt into Apache, PHP-FPM, Apache PHP integration and Tomcat by adding `--web` to the actual installation command. Distribution package hooks may start or enable web services. Install them on a host intended for that use.

The script uses the enabled repositories. If some packages are unavailable, it lists them, installs the available packages and exits with status **2**. Review the list before continuing. On Rocky/AlmaLinux, some optional tools or development headers may require EPEL or CRB. Ubuntu may require Universe for optional packages. Use distribution documentation to enable a repository you trust, or use the corresponding archive route below. Exit status **1** means an operation failed. Running `packages --plan` displays package names and alternatives and makes no changes. See [Microsoft's Linux dependencies](https://learn.microsoft.com/en-us/dotnet/core/install/linux-scripted-manual#dependencies) and [openSUSE notes](https://learn.microsoft.com/en-us/dotnet/core/install/linux-opensuse).

## 2. Add versions under /opt/sasd

```bash
sudo ./tools/install_development_tools.py install dotnet 10 --link current
sudo ./tools/install_development_tools.py install dotnet 8 --link legacy
sudo ./tools/install_development_tools.py install temurin 21 --link current
sudo ./tools/install_development_tools.py install corretto 21 --link candidate

/opt/sasd/toolchains/dotnet/current/dotnet --list-sdks
/opt/sasd/toolchains/dotnet/legacy/dotnet --list-sdks
/opt/sasd/toolchains/java/temurin/current/bin/java -version
/opt/sasd/toolchains/java/corretto/candidate/bin/java -version
```

Each `.NET` SDK has a separate SDK root. Omitting its version selects channel 10. Channel numbers select the latest SDK recorded by Microsoft at install time. Use an exact SDK version such as `10.0.405` to repeat the same installation. Choose .NET 8 explicitly for projects that require it and check its support status for the host and project. Temurin and Corretto accept Java major versions 8, 11, 17, 21 or 25 and resolve the current vendor build for that major. Use the resulting version path for a fixed build. Built-in .NET, Temurin, Corretto and Node.js downloads target glibc Linux on x86-64 or AArch64. They use the vendor's checksum over HTTPS. See [Microsoft](https://learn.microsoft.com/en-us/dotnet/core/install/linux-scripted-manual#validate-the-binaries), [Adoptium](https://adoptium.net/installation/archives/) and [Amazon Corretto](https://docs.aws.amazon.com/corretto/latest/corretto-21-ug/downloads-list.html).

| `install` argument | Source and installation directory |
| --- | --- |
| `dotnet [8\|10\|SDK]` | Microsoft SDK → `toolchains/dotnet/SDK` |
| `temurin MAJOR`, `corretto MAJOR` | Provider JDK → `toolchains/java/PROVIDER/MAJOR/BUILD` |
| `oracle BUILD --archive FILE --digest HASH` | Locally obtained Oracle JDK → `toolchains/java/oracle/MAJOR/BUILD` |
| `openjdk BUILD --url URL --digest HASH` | Explicit upstream JDK → `toolchains/java/openjdk/MAJOR/BUILD` |
| `nodejs VERSION` | Node.js with npm → `toolchains/nodejs/VERSION` |
| `gcc VERSION --digest HASH` | GCC source with C, C++, GNU Fortran, Objective-C and Objective-C++ → `toolchains/gcc/VERSION` |
| `llvm VERSION --digest HASH` | LLVM source with Clang and LLD → `toolchains/llvm/VERSION` |
| `python`, `perl`, `cobol`, `php`, `assembler` followed by `VERSION --digest HASH` | CPython, Perl, GnuCOBOL, PHP CLI/FPM or NASM source → `toolchains/TOOL/VERSION` |
| `tomcat VERSION` | Apache Tomcat release → `servers/tomcat/VERSION` |
| `apache VERSION --digest HASH` | Apache HTTP Server source → `servers/apache/VERSION` |

Paths in the table are relative to `/opt/sasd`. Use a full release version for source recipes. Supply the verified publisher SHA-256 or SHA-512 hex digest wherever `--digest` appears. For source releases published with signatures, verify the signature against the publisher's key before calculating the digest. For Tomcat the script checks Apache's SHA-512 sidecar by default. For a release moved off the current Apache download site, supply its verified `--url` and digest. An explicit `--archive` also accepts a locally verified release. These overrides expect a tar archive with one top-level directory, or the flat Microsoft SDK archive for .NET. For an explicit prebuilt archive of a tool with a source recipe, pass `--binary` as well. Publisher license files travel with the archive or source installation when supplied by the publisher. Review the applicable license before use, especially for Oracle Java 8. Obtain Oracle archives yourself through an authorized channel.

The default build identity is the non-root user who invoked `sudo`. Specify `--build-user USER` when calling from a root shell. Use a trusted build account on a designated development host. Source builds need compatible system compilers, headers and sufficient disk space. LLVM and GCC can take substantial time and memory. `--jobs 2` is the default. Check the upstream requirements for the chosen version if configure or build fails. For GCC-produced programs that require newer shared runtime libraries, select those libraries in the project environment. Use the Tomcat or HTTP Server configuration for the project before starting either from `/opt`.

## 3. Select and verify a version

| Link | Meaning |
| --- | --- |
| `current` | Approved project toolchain default |
| `previous` | Prior default for rollback |
| `candidate` | Version being evaluated |
| `legacy` | Version selected for compatibility work |

`install` changes these relative symlinks only with `--link`. Switching `current` remembers its previous target in `previous`. Use `link` to select an already installed version, passing `MAJOR/BUILD` for Java and the exact installed version for other tools. For example, these lines select a candidate and set the project shell's environment:

```bash
sudo ./tools/install_development_tools.py link dotnet candidate 10.0.405
export DOTNET_ROOT=/opt/sasd/toolchains/dotnet/current
export PATH="$DOTNET_ROOT:$PATH"
dotnet --version
```

Set `JAVA_HOME` from the chosen provider's directory and prepend its `bin` for Java. Set paths in the project user's environment. Pin the concrete version path for reproducible builds. The script publishes only a verified archive with the expected layout and records its source and digest in `.asei-toolchain.json`. Check the first run with the relevant `--version` or `-version` command as the project user. A digest mismatch or unexpected layout stops the install before publishing a version or updating links. If a link operation fails after publication, check the installed directory and rerun `link`. A conflicting artifact in the same version directory is refused.

For removal, stop any builds or services using the version and move or unlink its named references first. Check project-specific pins as well. Remove the exact version directory identified by its receipt with your normal administration tools. Distribution packages are removed through the distribution's package manager after reviewing which other users and packages rely on them.
