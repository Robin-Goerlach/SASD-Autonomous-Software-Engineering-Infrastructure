# Projekt-Entwicklungswerkzeuge unter Linux installieren

[English](DEVELOPMENT-TOOLS.md) · [ASEI-Anwenderhandbuch](USER-MANUAL.de.md)

Führe die Befehle aus einem vertrauenswürdigen Checkout auf dem vorgesehenen Entwicklungsrechner aus. Das Skript nutzt den Paketmanager der Distribution und kann einzelne Versionen unter `/opt/sasd` ergänzen. Die [ASEI-Verwaltungsvorschau](USER-MANUAL.de.md#4-asei-installieren) hat einen eigenen Installationsablauf und Python-Interpreter.

## 1. Distributionspakete installieren

Das Skript benötigt System-Python ab 3.9. Auf einem Minimalsystem ohne Python installiere zuerst `python3` über APT, DNF oder Zypper. Für Installationen aus Archiven verwende ein aktualisiertes Python-Paket, das `tarfile.data_filter` bereitstellt.

```bash
./tools/install_development_tools.py packages --plan --web --build-deps --dotnet-deps
sudo ./tools/install_development_tools.py packages --build-deps --dotnet-deps
```

| System | Paketmanager |
| --- | --- |
| Debian, Ubuntu | APT |
| Rocky Linux, AlmaLinux | DNF |
| openSUSE Leap, Tumbleweed, Slowroll | Zypper |

Die Paketliste umfasst GCC und Clang, GNU Fortran und Objective-C, GnuCOBOL, Assembler, das OpenJDK der Distribution, PHP CLI, Perl, Python, Node.js/npm, SQLite, .NET 10 soweit verfügbar, sowie gängige Build- und Debugging-Werkzeuge. `--build-deps` ergänzt Header und Werkzeuge für Quellcode-Builds. `--dotnet-deps` ergänzt Systembibliotheken für ein SDK aus einem Archiv. Wenn du Apache, PHP-FPM, die Apache-PHP-Integration und Tomcat installieren willst, füge `--web` beim tatsächlichen Installationsaufruf hinzu. Die Paketskripte der Distribution können Webdienste starten oder aktivieren. Verwende dafür einen Rechner, der für diesen Einsatz vorgesehen ist.

Das Skript nutzt die aktivierten Paketquellen. Fehlen Pakete, listet es diese auf, installiert die verfügbaren Pakete und meldet Exitcode **2**. Prüfe die Liste vor dem nächsten Schritt. Unter Rocky/AlmaLinux können einige optionale Werkzeuge oder Entwicklungsheader EPEL oder CRB erfordern. Ubuntu kann für optionale Pakete Universe voraussetzen. Aktiviere eine vertrauenswürdige Quelle nach der Dokumentation deiner Distribution oder nutze den entsprechenden Archivweg unten. Exitcode **1** meldet einen Fehler bei einem Vorgang. `packages --plan` zeigt Paketnamen und Alternativen und führt keine Änderungen aus. Siehe [Microsofts Linux-Abhängigkeiten](https://learn.microsoft.com/en-us/dotnet/core/install/linux-scripted-manual#dependencies) und [Hinweise zu openSUSE](https://learn.microsoft.com/en-us/dotnet/core/install/linux-opensuse).

## 2. Versionen unter /opt/sasd ergänzen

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

Jedes .NET-SDK hat ein eigenes SDK-Verzeichnis. Ohne Versionsangabe wählt das Skript den Kanal 10. Eine Kanalnummer installiert das bei Microsoft zum Installationszeitpunkt aktuell gelistete SDK. Mit einer konkreten SDK-Version wie `10.0.405` wiederholst du dieselbe Installation. Wähle .NET 8 ausdrücklich für Projekte, die es benötigen, und prüfe den Supportstatus für Rechner und Projekt. Temurin und Corretto akzeptieren die Java-Hauptversionen 8, 11, 17, 21 oder 25 und ermitteln den aktuellen Build des Anbieters für diese Hauptversion. Verwende den resultierenden Versionspfad, wenn ein Build fest vorgegeben sein soll. Die integrierten Downloads für .NET, Temurin, Corretto und Node.js sind für Linux mit glibc auf x86-64 oder AArch64 vorgesehen. Sie verwenden die Prüfsumme des Herstellers über HTTPS. Siehe [Microsoft](https://learn.microsoft.com/en-us/dotnet/core/install/linux-scripted-manual#validate-the-binaries), [Adoptium](https://adoptium.net/installation/archives/) und [Amazon Corretto](https://docs.aws.amazon.com/corretto/latest/corretto-21-ug/downloads-list.html).

| Argument für `install` | Quelle und Installationsverzeichnis |
| --- | --- |
| `dotnet [8\|10\|SDK]` | Microsoft-SDK → `toolchains/dotnet/SDK` |
| `temurin MAJOR`, `corretto MAJOR` | Anbieter-JDK → `toolchains/java/PROVIDER/MAJOR/BUILD` |
| `oracle BUILD --archive FILE --digest HASH` | Lokal bezogenes Oracle-JDK → `toolchains/java/oracle/MAJOR/BUILD` |
| `openjdk BUILD --url URL --digest HASH` | Explizit angegebenes Upstream-JDK → `toolchains/java/openjdk/MAJOR/BUILD` |
| `nodejs VERSION` | Node.js mit npm → `toolchains/nodejs/VERSION` |
| `gcc VERSION --digest HASH` | GCC-Quellcode mit C, C++, GNU Fortran, Objective-C und Objective-C++ → `toolchains/gcc/VERSION` |
| `llvm VERSION --digest HASH` | LLVM-Quellcode mit Clang und LLD → `toolchains/llvm/VERSION` |
| `python`, `perl`, `cobol`, `php`, `assembler` gefolgt von `VERSION --digest HASH` | Quellcode von CPython, Perl, GnuCOBOL, PHP CLI/FPM oder NASM → `toolchains/TOOL/VERSION` |
| `tomcat VERSION` | Apache-Tomcat-Release → `servers/tomcat/VERSION` |
| `apache VERSION --digest HASH` | Apache-HTTP-Server-Quellcode → `servers/apache/VERSION` |

Pfade in der Tabelle sind relativ zu `/opt/sasd`. Gib beim Quellcode-Build die vollständige Release-Version an. Übergib überall, wo `--digest` angegeben ist, die verifizierte SHA-256- oder SHA-512-Prüfsumme des Herausgebers in Hexschreibweise. Falls ein Quellcode-Release mit Signatur veröffentlicht wurde, prüfe sie mit dem Schlüssel des Herausgebers, bevor du den Hash berechnest. Für Tomcat prüft das Skript standardmäßig die SHA-512-Datei von Apache. Liegt ein Release außerhalb des aktuellen Apache-Downloadbereichs, gib den geprüften Download mit `--url` und der Prüfsumme an. `--archive` akzeptiert auch ein lokal geprüftes Release. Diese Angaben erwarten ein Tar-Archiv mit einem gemeinsamen Hauptverzeichnis, bei .NET das flache Microsoft-SDK-Archiv. Für ein ausdrücklich angegebenes Binärarchiv eines Werkzeugs mit Quellcode-Build verwende zusätzlich `--binary`. Mitgelieferte Lizenzdateien bleiben bei der Archiv- oder Quellcodeinstallation erhalten, sofern der Herausgeber sie beilegt. Prüfe die anwendbare Lizenz vor der Nutzung, besonders bei Oracle Java 8. Beziehe Oracle-Archive selbst aus einer autorisierten Quelle.

Das Skript baut standardmäßig als der Benutzer ohne Root-Rechte, der `sudo` aufgerufen hat. Gib beim Aufruf aus einer Root-Shell `--build-user USER` an. Verwende ein vertrauenswürdiges Build-Konto auf dem vorgesehenen Entwicklungsrechner. Quellcode-Builds benötigen kompatible Systemcompiler, Header und ausreichend Plattenplatz. LLVM und GCC können viel Zeit und Arbeitsspeicher benötigen. Standard ist `--jobs 2`. Prüfe bei einem Fehler während der Konfiguration oder beim Build die Upstream-Anforderungen der gewählten Version. Wenn mit GCC gebaute Programme neuere dynamische Laufzeitbibliotheken benötigen, wähle diese in der Projektumgebung aus. Verwende die Tomcat- oder HTTP-Server-Konfiguration des Projekts, bevor du einen der Server aus `/opt` startest.

## 3. Version auswählen und prüfen

| Link | Bedeutung |
| --- | --- |
| `current` | Freigegebener Standard für die Projekt-Toolchain |
| `previous` | Vorheriger Standard für einen Rollback |
| `candidate` | Version zur Erprobung |
| `legacy` | Ausgewählte Version für Kompatibilitätsarbeiten |

`install` ändert diese relativen symbolischen Links nur mit `--link`. Beim Wechsel von `current` speichert das Skript dessen bisheriges Ziel in `previous`. Mit `link` wählst du eine bereits installierte Version. Gib für Java `MAJOR/BUILD` und für die übrigen Werkzeuge die genaue installierte Version an. Diese Befehle wählen beispielsweise einen Kandidaten und setzen die Umgebung der Projekt-Shell:

```bash
sudo ./tools/install_development_tools.py link dotnet candidate 10.0.405
export DOTNET_ROOT=/opt/sasd/toolchains/dotnet/current
export PATH="$DOTNET_ROOT:$PATH"
dotnet --version
```

Für Java setze `JAVA_HOME` auf das gewählte Anbieterverzeichnis und stelle dessen `bin` im Suchpfad voran. Setze Pfade in der Umgebung des Projektbenutzers. Für reproduzierbare Builds verwende den konkreten Versionspfad. Das Skript veröffentlicht ein geprüftes Archiv mit der erwarteten Struktur und zeichnet Quelle und Prüfsumme in `.asei-toolchain.json` auf. Prüfe den ersten Start als Projektbenutzer mit `--version` oder `-version`. Bei abweichender Prüfsumme oder unerwartetem Aufbau endet die Installation, bevor das Skript eine Version veröffentlicht oder Links aktualisiert. Scheitert eine Link-Operation nach dem Veröffentlichen, prüfe das installierte Verzeichnis und führe `link` erneut aus. Ein abweichendes Artefakt im selben Versionsverzeichnis wird abgelehnt.

Für die Deinstallation beende Builds und Dienste, die die Version verwenden. Stelle ihre benannten Links vorher um oder entferne sie und prüfe auch feste Pfade in Projekten. Entferne das anhand seines Installationsnachweises identifizierte Versionsverzeichnis mit deinen üblichen Verwaltungswerkzeugen. Entferne Distributionspakete über den Paketmanager, nachdem du geprüft hast, welche anderen Benutzer und Pakete davon abhängen.
