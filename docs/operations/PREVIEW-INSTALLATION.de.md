# Erste private Testinstallation – reine ASEI-Verwaltungsvorschau

[English](PREVIEW-INSTALLATION.md)

Entwicklergetestet 17.12.2026. Nur für entbehrliche Linux-VM und synthetische Daten empfohlen; kein Release, keine Stufe-1-Abnahme und keine Agentenausführung. Voraussetzungen: Bediener ohne Root, vertrauenswürdiger sauberer Git-Checkout, Python 3.10+ mit venv, sqlite3 und zlib. Nur unter Linux/Python 3.13.5/SQLite 3.46.1 getestet.

## Installation und Funktionstest
Aus gewünschter sauberer Repository-Wurzel ausführen; Revision vorher prüfen. Neues privates Testverzeichnis verwenden. Bei Fehler stoppen; vorhandenes Verzeichnis nicht überschreiben.

```bash
git status --short
python3 --version
python3 -c 'import sqlite3, venv, zlib; print(sqlite3.sqlite_version)'
umask 077
mkdir -m 700 "$HOME/asei-test"
base=$(realpath "$HOME/asei-test")
prefix="$base/asei-preview"
python3 -I -B tools/manage_preview.py install \
  --prefix "$prefix" --source-revision "$(git rev-parse HEAD)"
mkdir -m 700 "$base/state"
db="$base/state/state.sqlite"
"$prefix/sdm" --help
"$prefix/sdm" --database "$db" init
"$prefix/sdm" --database "$db" list
```

Erwartet bei init für die ursprüngliche getestete Installationsbasis: schema_version 5 und dispatch_enabled false. Aktueller Entwicklungsquellstand nutzt Schema 7; Schema-7-Daten nicht mit einer Schema-5- oder Schema-6-Installation öffnen. Keine produktive Migration oder Downgrade unterstützt. Liste: keine Aufträge, null ungeklärte Versuche. Synthetische Registrierung siehe [Verwaltungs-CLI](../components/sdm/MANAGEMENT-CLI.de.md); Quellaufruf durch "$prefix/sdm" ersetzen. Kein approve/run/cancel. Keine Geheimnisse oder Betriebsdaten.

Installer erzeugt runtime (venv ohne pip, gemeinsamer Basisinterpreter/Standardbibliothek), sdm.pyz, sdm-Starter, LICENSE, manifest.json. Kein Root, Download, Systemdateien, Dienste oder globaler PATH-Eingriff. Manifest erfasst Eintragstyp, Rechte, Eigentümer/Gruppe, SHA-256 regulärer Dateien, Linkziel, Python und vom Bediener angegebene Quellrevision (nicht unabhängig verifiziert). Checkout und Manifest aufbewahren. Keine Daten unter dem Installationspfad.

## Entfernung und Neuinstallation
Vorschaubefehle vorher beenden. Zuerst Trockenlauf prüfen.

```bash
python3 -I -B tools/manage_preview.py uninstall --prefix "$prefix"
# Review / Plan prüfen before applying:
python3 -I -B tools/manage_preview.py uninstall --prefix "$prefix" --apply
```

Geänderte/nicht inventarisierte Dateien und unsichere Typen verhindern Entfernung. Links werden entfernt, nicht verfolgt. Externe Daten, Datenbank, Checkout und gemeinsames Python bleiben. Neuinstallation kann kompatible erhaltene Daten lesen. Private kanonische Hierarchie vorausgesetzt, keine Mounts im Installationspfad, konkurrierende Änderungen oder nicht vertrauenswürdigen Prozesse gleicher UID. Manifest ist keine Signatur; kein Schutz gegen Rennen mit bösartigen Änderungen. Teilfehler manuell untersuchen, keine automatische Reparatur oder Bereinigung. Keine Upgrade-, Backup-, Rollback-, Migrations- oder Purge-Automatisierung. Siehe [Nachweise](../components/sdm/FIRST-INCREMENT.de.md). Als Nächstes: Referenzhost und tatsächliche Isolation/Codex prüfen; Dispatch bleibt deaktiviert.
