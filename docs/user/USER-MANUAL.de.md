# ASEI – Anwenderhandbuch

[English](USER-MANUAL.md)

**SASD Autonomous Software Engineering Infrastructure (ASEI)**  
Stand: 17.12.2026 · Erste installierbare Verwaltungsvorschau · Datenbankschema 5

Dieses Handbuch richtet sich an Menschen, die ASEI zum ersten Mal kennenlernen. Kenntnisse der Projektplanung, des Quellcodes oder eines KI-Entwicklungsagenten sind nicht erforderlich. Für die praktischen Übungen genügen grundlegende Kenntnisse einer Linux-Shell. Alle Beispiele sind für einen entbehrlichen Testrechner bzw. eine virtuelle Maschine und synthetische Daten bestimmt.

**Wichtig:** Die Vorschau verwaltet Aufträge und zeigt gespeicherte Informationen an. Sie startet noch keine Entwicklungsagenten. Sie ist kein Produktivrelease, keine Abnahme von Stufe 1 und kein Nachweis vollständiger Prozessisolation. Die unten verwendete Programmrevision ist die entwicklergetestete Installationsbasis `cb26c781a0da927d1504b891ac5ea52930fdd756`. Dieses Handbuch kann in einer späteren Dokumentationsrevision liegen.

## 1. Was ist ASEI?

ASEI ist eine Infrastruktur zur kontrollierten KI-gestützten Softwareentwicklung. Langfristig soll sie umfangreiche Entwicklungsarbeiten organisieren, überwachen und über Unterbrechungen hinweg fortführen. Anders als ein einzelner Chat oder ein einzelner Coding-Agent soll die Infrastruktur die Aufträge, Freigaben, Ressourcen, Ergebnisse und Nachweise dauerhaft verwalten.

Der **SASD Development Manager (SDM)** ist die zentrale operative Komponente von ASEI. Er soll Aufträge koordinieren und externe Entwicklungsagenten, Compiler sowie Testprogramme kontrolliert verwenden. Codex ist als erster realer Agent vorgesehen; der Kern soll nicht von einem einzelnen Anbieter abhängen.

Ein typischer späterer Ablauf wäre: Der Mensch legt Ziel, erlaubten Arbeitsumfang, Budget und Abnahmekriterien fest. SDM verwaltet den Auftrag, prüft die Autorisierung und die Ausführungsbedingungen, startet einen geeigneten Agenten, sammelt Beobachtungen und veranlasst eine unabhängige Prüfung. Erst deren Ergebnisse und notwendige menschliche Freigaben erlauben die Abnahme. Eine Unterbrechung wird nicht mit Erfolg verwechselt; ein ungeklärter Ausführungsversuch darf nicht blind wiederholt werden.

ASEI soll operative Arbeit automatisieren, nicht eigenmächtig Unternehmensziele, Produktanforderungen, Sicherheitsregeln oder Releases bestimmen. Es soll weder Codex ersetzen noch dessen Kontingente umgehen. Auch vorhandene Versionsverwaltung und CI/CD werden dadurch nicht grundsätzlich ersetzt.

## 2. Was kann ich heute damit tun?

| Funktion | Stand der Vorschau |
| --- | --- |
| Private Installation und kontrollierte Deinstallation | Nutzbar auf Testsystemen |
| Entwicklungsdatenbank initialisieren | Nutzbar |
| Synthetische Aufträge registrieren und auflisten | Nutzbar |
| Gespeicherten Status und Ergebnisberichte abfragen | Nutzbar |
| Freigaben, Versuche und Prozessbeobachtungen | Interne, entwicklergetestete Bausteine; keine Bedienbefehle zur Ausführung/Freigabe |
| Echte Codex-Aufträge, vollständige Prozessbaum-Isolation | Noch nicht betriebsbereit |
| Unabhängige Abnahme, automatische Wiederaufnahme und Quota-Steuerung | Geplant bzw. noch unvollständig |
| Hintergrunddienst, Weboberfläche, automatische Updates, Windows/macOS | Nicht Bestandteil dieser Vorschau |

Ein Auftrag in dieser Vorschau ist ein gespeicherter Arbeitsauftrag, kein laufendes Programm. Man kann damit den späteren Verwaltungsablauf kennenlernen und die Installation testen. Ein reales Softwareprojekt wird noch nicht bearbeitet.

## 3. Voraussetzungen und Vorbereitung

Verwende eine Linux-VM oder einen separaten entbehrlichen Testrechner, ein normales Benutzerkonto ohne Root-Rechte und eine vertrauenswürdige lokale Verzeichnishierarchie. Fremde Prozesse mit derselben Benutzer-ID dürfen nicht auf die Installation oder ihre Daten zugreifen können. Keine Mounts innerhalb des Installationspfades und keine konkurrierenden Verwaltungsoperationen. Die Schutzprüfungen der Vorschau sind keine Sicherheitsgrenze gegenüber bösartigen Prozessen derselben UID.

Benötigt werden:

- Linux mit funktionierender Shell und üblichen Dateisystemwerkzeugen (`realpath`, `mkdir`).
- Git zum Beschaffen und Überprüfen des Quellcodes; Netzwerkzugriff für den Clone oder ein zuvor geprüftes lokales Repository.
- Python 3.10 oder höher als technische Untergrenze, mit den Standardbibliotheksmodulen `venv`, `sqlite3` und `zlib`. Entwicklertests wurden bislang unter Linux mit Python 3.13.5 und SQLite 3.46.1 ausgeführt. Eine Freigabe sämtlicher Distributionen und Python-Versionen liegt nicht vor.
- Schreibberechtigung im eigenen privaten Testverzeichnis sowie ausreichend freier Speicherplatz. Eine belastbare Hardware-Mindestanforderung wurde noch nicht ermittelt.

Für diese Verwaltungsvorschau braucht man **weder Codex noch Node.js, einen API-Schlüssel, einen Datenbankserver, pip oder zusätzliche Python-Pakete**. Der Installer lädt nichts aus dem Internet. Ein späterer Agentenbetrieb hat weitere Anforderungen.

Prüfe zunächst:

```bash
id -u
uname -s
git --version
python3 --version
python3 -c 'import venv, sqlite3, zlib; print(sqlite3.sqlite_version)'
command -v realpath
```

`id -u` darf nicht 0 ausgeben; `uname -s` soll Linux melden. Fehlt ein Programm oder Modul, installiere das passende Distributionspaket separat über den üblichen Paketmanager bzw. bitte den Administrator darum. Auf Debian-/Ubuntu-Systemen heißen die typischen Pakete `git`, `python3` und `python3-venv`; die tatsächliche Python-Version und Modulverfügbarkeit sind anschließend erneut zu prüfen. ASEI selbst wird nicht mit sudo installiert. Bei Fehlern nicht mit den folgenden Schritten fortfahren.

## 4. ASEI installieren

Unter [Projekt-Entwicklungswerkzeuge unter Linux installieren](DEVELOPMENT-TOOLS.de.md) findest du das Skript für den Entwicklungsrechner, die Distributionspakete und die versionierten SDKs unter `/opt/sasd`. Die folgenden Schritte installieren die ASEI-Verwaltungsvorschau in einem privaten Verzeichnis.

### 4.1 Quellcode beschaffen

Öffne eine Shell in einem Verzeichnis, in dem noch kein gleichnamiger Checkout existiert:

```bash
git clone https://github.com/Robin-Goerlach/SASD-Autonomous-Software-Engineering-Infrastructure.git
cd SASD-Autonomous-Software-Engineering-Infrastructure
git checkout --detach cb26c781a0da927d1504b891ac5ea52930fdd756
git rev-parse HEAD
git status --short
```

Die Revision muss der oben genannten Testbasis entsprechen, und `git status --short` soll leer sein. Eine Revision identifiziert den Quellstand; sie ersetzt keine Prüfung der Vertrauenswürdigkeit. Verwende einen bekannten, vertrauenswürdigen Checkout. Behalte ihn auch für die spätere Entfernung.

### 4.2 Private Installation anlegen

Führe die folgenden Befehle in derselben Shell aus. Das Verzeichnis `$HOME/asei-test` muss neu sein. Existiert es schon, wähle bewusst einen anderen neuen Testpfad; überschreibe nichts. Stoppe nach jedem Fehler.

```bash
umask 077
mkdir -m 700 "$HOME/asei-test"
base=$(realpath "$HOME/asei-test")
prefix="$base/asei-preview"
python3 -I -B tools/manage_preview.py install \
  --prefix "$prefix" --source-revision "$(git rev-parse HEAD)"
```

Der Installer erzeugt eine private Python-Umgebung ohne pip, ein ZIP-Programmarchiv, einen Starter, die Lizenz und das Inventar. Er verändert keine Systemdateien, installiert keinen Dienst und ändert den globalen PATH nicht. Das Basis-Python und seine Standardbibliothek bleiben gemeinsam genutzte Voraussetzungen; die venv ist keine vollständig eigenständige Python-Distribution. Der Revisionswert im Manifest ist eine Bedienerangabe, keine unabhängige Signaturprüfung.

Erwartete Ausgabe (Beispielpfade):

```json
{
  "launcher": "/home/test/asei-test/asei-preview/sdm",
  "manifest": "/home/test/asei-test/asei-preview/manifest.json",
  "dispatch_enabled": false
}
```

### 4.3 Programm und Daten trennen

```text
asei-test/
  asei-preview/       Programmdateien – nicht verändern
    runtime/          private Python-Umgebung
    sdm.pyz           Programmarchiv
    sdm               ausführbarer Starter
    LICENSE
    manifest.json     Installationsinventar
  state/              separate Anwendungsdaten (gleich anzulegen)
    state.sqlite      Auftragsdatenbank
    job.json          Beispielspezifikation
```

```bash
mkdir -m 700 "$base/state"
db="$base/state/state.sqlite"
"$prefix/sdm" --help
"$prefix/sdm" --database "$db" init
"$prefix/sdm" --database "$db" list
```

Die Initialisierung liefert `{"schema_version": 5, "dispatch_enabled": false}` (formatiert als JSON). Bei der leeren Datenbank meldet list keine Aufträge und null ungeklärte Versuche. Damit ist der erste Funktionstest bestanden, **nicht** der Test echter Agentenausführung.

Die Datenbank muss einen absoluten, kanonischen Pfad haben. Ihr direktes Elternverzeichnis muss dem Bediener gehören und für andere Benutzer gesperrt sein, die Datei ebenfalls (typisch 0700 und 0600). Symbolische Links, Hardlinks und nicht reguläre Datenbankdateien werden abgewiesen. Keine Daten unterhalb von `asei-preview` speichern.

## 5. ASEI benutzen – erster eigener Auftrag

### 5.1 Eine Beispielspezifikation schreiben

Ein Auftrag beschreibt später ein begrenztes Entwicklungsziel. Heute wird er lediglich dauerhaft gespeichert. Lege in der gerade erzeugten Testumgebung eine synthetische JSON-Datei an:

```bash
cat > "$base/state/job.json" <<'JSON'
{
  "project_id": "beispielprojekt",
  "objective": "Eine reine Additionsfunktion implementieren",
  "base_commit": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "allowed_scope": "src/example.py",
  "criteria_ref": "test-1",
  "policy_ref": "policy-1",
  "approval_ref": "reference-only"
}
JSON
```

| Feld | Bedeutung |
| --- | --- |
| project_id | Kennung des Projekts |
| objective | Gewünschtes Ergebnis |
| base_commit | Vorgesehene Ausgangsrevision des Projekts |
| allowed_scope | Erlaubter Arbeitsumfang |
| criteria_ref | Verweis auf die späteren Abnahmekriterien |
| policy_ref | Verweis auf die geltenden Regeln |
| approval_ref | Verweis auf eine vorgesehene Freigabe, nicht die Freigabe selbst |

Das Beispiel verweist absichtlich auf keinen echten Git-Commit und keine wirksame Freigabe. Die Vorschau prüft diese Angaben nur syntaktisch. Genau diese sieben Felder müssen vorhanden sein, jeweils als nichtleere Zeichenkette. UTF-8, reguläre Datei, maximal 64 KiB, keine doppelten Schlüssel und keine zusätzlichen Felder. Keine Zugangsdaten, personenbezogenen oder produktiven Projektinformationen verwenden.

### 5.2 Auftrag registrieren

```bash
"$prefix/sdm" --database "$db" submit "$base/state/job.json"
```

Beispiel:

```json
{
  "job_id": "12345678-1234-4234-8234-123456789abc",
  "state": "CREATED",
  "dispatch_enabled": false
}
```

Die tatsächliche UUID wird automatisch erzeugt. Kopiere sie für die folgenden Befehle; die Beispiel-ID nicht verwenden. Jeder erneute erfolgreiche submit-Aufruf erzeugt einen neuen Auftrag. Es gibt noch keinen Deduplizierungs-, Änderungs- oder Löschbefehl.

### 5.3 Aufträge und Status ansehen

```bash
"$prefix/sdm" --database "$db" list
read -r job_id
# Hier die tatsächlich ausgegebene UUID eingeben und Enter drücken.
"$prefix/sdm" --database "$db" status "$job_id"
"$prefix/sdm" --database "$db" report "$job_id"
```

`list` zeigt alle registrierten Aufträge. `status` zeigt die Zusammenfassung eines Auftrags und den Zustand des gespeicherten Freigabenachweises. `report` ergänzt vorhandene Versuche und Beobachtungen. Für den neuen Beispielauftrag sind CREATED, MISSING, null ungeklärte Versuche (global, sofern nur diese Übung verwendet wurde) und eine leere Versuchsliste zu erwarten.

Die Ausgaben sind JSON. Sie lassen sich später auch in Skripte integrieren. Sie enthalten nicht den vollständigen Auftragstext und keine rohen Prozessausgaben. Bezeichner können trotzdem vertraulich sein; Berichte nicht unbedacht veröffentlichen.

### 5.4 Was bedeuten die Statusinformationen?

| Feld/Wert | Bedeutung |
| --- | --- |
| CREATED | Auftrag registriert; keine Ausführungsberechtigung |
| READY | Gespeicherter interner Zustand; allein keine Erlaubnis zur Ausführung |
| RECOVERY_REQUIRED | Ungeklärte Beobachtung oder Unterbrechung; kein blindes Wiederholen |
| approval_status: MISSING | Kein Freigabenachweis gespeichert |
| RECORDED / EXPIRED / REVOKED / SPECIFICATION_MISMATCH | Nachweis gespeichert / abgelaufen / widerrufen / Spezifikation weicht ab |
| spec_revision | Revision der Auftragsspezifikation (derzeit 1) |
| state_version | Version des Auftragszustandes zur Erkennung veralteter Änderungen |
| unresolved_attempts | Anzahl ungeklärter Versuche in der gesamten Datenbank |
| dispatch_enabled: false | Die Vorschau führt keine Aufträge aus |
| attempts / observation | Gespeicherte Versuche bzw. Prozessmetadaten, falls vorhanden |

Beobachtete Exit-Codes, PID, Start-/Endzeit und Stoppgrund sind keine unabhängige Abnahme. Ein Exit-Code 0 bedeutet nicht, dass die Software korrekt ist. Ein Bericht ist eine Momentaufnahme der Datenbank, keine Prüfung der gegenwärtig laufenden OS-Prozesse.

### 5.5 Befehlsübersicht

| Befehl | Wirkung |
| --- | --- |
| sdm --help | Hilfe anzeigen |
| sdm --database DATEI init | Datenbank anlegen bzw. unterstütztes Schema migrieren |
| sdm --database DATEI submit JSONDATEI | Inerten Auftrag registrieren |
| sdm --database DATEI list | Aufträge auflisten |
| sdm --database DATEI status UUID | Gespeicherten Status abfragen |
| sdm --database DATEI report UUID | Status und Beobachtungen lesen |

Hier steht sdm für `"$prefix/sdm"`, solange kein eigener PATH-Eintrag eingerichtet ist. DATEI, JSONDATEI und UUID sind Platzhalter. Die globale Option --database steht vor dem Unterbefehl. Es gibt bewusst kein run, approve, cancel, reconcile oder delete. Interne Python-APIs und SQL-Änderungen sind keine alternativen Benutzerbefehle.

Rückgabecodes: 0 = Erfolg; 1 = Operation verweigert oder fehlgeschlagen; 2 = ungültige CLI-Argumente; 3 = unbekannter Auftrag in gültiger Datenbank. Hilfe erscheint als Text, erfolgreiche Operationen als JSON auf stdout, Fehler auf stderr.

### 5.6 Nach einem Neustart weiterarbeiten

Es läuft kein ASEI-Hintergrunddienst. Alle erfolgreich registrierten Aufträge sind in SQLite gespeichert. Setze in einer neuen Shell die Pfade erneut:

```bash
base=$(realpath "$HOME/asei-test")
prefix="$base/asei-preview"
db="$base/state/state.sqlite"
"$prefix/sdm" --database "$db" list
```

Benutze die alte Datenbank, nicht eine neue, wenn du vorhandene Aufträge sehen möchtest. Leseoperationen legen keine fehlende Datenbank an und migrieren sie nicht. `init` kann vorhandene unterstützte Datenbankschemata ändern; verwende es nicht unbedacht auf alten Daten. Vor einer späteren Migration konsistente Sicherung und Wiederherstellung prüfen.

## 6. ASEI deinstallieren und erneut installieren

Beende alle Vorschaukommandos. Wechsle in den ursprünglichen vertrauenswürdigen Checkout der Installationsrevision. Setze base und prefix gegebenenfalls wie oben. Zuerst nur anzeigen lassen, was entfernt würde:

```bash
python3 -I -B tools/manage_preview.py uninstall --prefix "$prefix"
```

Der Trockenlauf meldet `apply: false`, die relativen Pfade der vorgesehenen Entfernung und `external_state_retained: true`. Prüfe den Plan. Nur wenn er ausschließlich erwartete Programmdateien enthält, führe die Entfernung ausdrücklich aus:

```bash
python3 -I -B tools/manage_preview.py uninstall --prefix "$prefix" --apply
```

Der Installer vergleicht Dateiarten, Rechte, Besitz, Prüfsummen und Linkziele mit dem Inventar. Veränderte oder zusätzliche Dateien verhindern die automatische Entfernung. Links werden entfernt, nicht verfolgt. Bei einem Konflikt nicht die Prüfung umgehen, nicht das Manifest passend editieren und nicht blind rekursiv löschen. Teilfehler erfordern manuelle Untersuchung. Manifest und Verzeichnishierarchie müssen vertrauenswürdig sein; kein Schutz gegen gleichzeitige feindliche Änderungen oder Mountwechsel.

Erhalten bleiben das separate Datenverzeichnis, die Datenbank, die Beispieldatei, der Git-Checkout und das gemeinsame Python. Eine reguläre Deinstallation ist kein Purge. Das Löschen von Anwendungsdaten gehört nicht zu diesem Verfahren.

Für eine Neuinstallation mit derselben geprüften Revision kann der ursprüngliche install-Befehl erneut ausgeführt werden, nachdem der alte Installationspfad erfolgreich entfernt wurde. Das vorhandene state-Verzeichnis nicht neu anlegen oder überschreiben. Anschließend list bzw. report mit der bisherigen Datenbank aufrufen. Automatische Upgrades, Backups, Rollbacks, Datenmigration zwischen Hosts und Purge stehen noch nicht zur Verfügung.

## 7. Fehlerbehebung

| Symptom | Vorgehen |
| --- | --- |
| Python oder Modul fehlt | Voraussetzungen erneut prüfen; passendes Paket separat installieren |
| Installer meldet FileExistsError | Vorhandenen Installationspfad nicht überschreiben; neuen privaten Testpfad wählen oder inventarisierte Entfernung prüfen |
| sdm nicht gefunden | Exakten absoluten Starterpfad `"$prefix/sdm"` verwenden, Variablen überprüfen |
| Root-Ausführung verweigert | Als normaler Testbenutzer anmelden, nicht sudo verwenden |
| Datenbankzugriff verweigert | Absoluten kanonischen Pfad, Eigentümer, private Rechte und vorhandenes Elternverzeichnis prüfen; keine Rechte pauschal öffnen |
| submit verweigert | JSON-Syntax, genau sieben Felder, UTF-8, 64-KiB-Grenze und reguläre Datei prüfen |
| Unbekannter Auftrag (Exit 3) | Datenbankpfad und tatsächlich erzeugte UUID prüfen |
| RECOVERY_REQUIRED / dispatch_enabled false | Erwartete Sperre nicht umgehen; keine SQL-Manipulation oder manuelle Agentenstarts als Ersatz |
| Entfernung verweigert | Manifest, zusätzliche/geänderte Dateien, Links und Rechte prüfen; keine Zwangsentfernung |
| Installations- oder Entfernungsabbruch | Pfad und Fehlermeldung dokumentieren, manuell untersuchen; keine automatische Reparatur behauptet |

Bei einer Fehlermeldung sind der genaue Befehl, Exit-Code (unmittelbar danach `echo $?`), Git-Revision, Betriebssystem- und Python-/SQLite-Version hilfreich. Keine Zugangsdaten, privaten Spezifikationen oder kompletten Datenbanken in öffentliche Fehlerberichte aufnehmen. Die CLI gibt absichtlich keine beliebigen Eingabetexte in Fehlermeldungen aus.

## 8. Vorbereitung des späteren Agentenbetriebs

Dieser Abschnitt dient nur der lesenden Bestandsaufnahme auf einem vorgesehenen Referenzrechner. Er ist **keine** Installationsanweisung für Codex, keine Änderung der Systemkonfiguration und keine Freigabe zur Agentenausführung.

```bash
cat /etc/os-release
uname -srmo
python3 --version
python3 -c 'import sqlite3; print(sqlite3.sqlite_version)'
git --version
cat /proc/1/comm
cat /proc/self/cgroup
findmnt /sys/fs/cgroup
command -v systemd-run
command -v codex
```

Falls Codex auf dem vertrauenswürdigen Referenzrechner bereits installiert ist, können `codex --version` und `codex exec --help` zur Schnittstellenprüfung ausgeführt werden. Keine Anmeldung oder Ausführung eines Entwicklungsauftrags im Rahmen dieses Handbuchs. Fehlende Programme bzw. lesend eingehängte cgroups sind zu dokumentieren, nicht durch ungeprüfte Root-Befehle zu umgehen. Verfügbarkeit eines Programms ist kein Nachweis funktionierender Isolation. Vor echtem Betrieb sind insbesondere getrennte Identitäten, geschützte Daten, externe Ressourcen-/Netzwerkgrenzen, vollständige Prozessbaumbeendigung, aktuelle Freigaben und unabhängige Verifikation nachzuweisen.

### Automatisierte lesende Bestandsaufnahme (neuerer Quellstand)

Aus einem vertrauenswürdigen aktuellen Checkout, der tools/check_reference_host.py enthält, als normaler Benutzer ohne Root-Rechte ausführen:

```bash
python3 -I -B tools/check_reference_host.py
```

Dieses separate Entwickler-/Administratorwerkzeug ist nicht im Starter der fixierten Verwaltungsvorschau enthalten. Es liefert JSON mit Python-/SQLite-Version, Voraussetzungen des möglichen systemd-/cgroup-v2-Backends, Mountmodus, sichtbaren Ressourcen-Controllern und PATH-Suche nach Codex und systemd-run. Es startet keines der Programme, kontaktiert keinen Anbieter und ändert keine Host-Einstellungen. Der tatsächliche Cgroup-Mitgliedschaftspfad und die Programmpfade werden nicht ausgegeben. Exit 0 bedeutet, dass der Bericht erzeugt wurde, nicht Betriebsbereitschaft. Eine leere Liste candidate_backend_blockers beweist weder Delegation, Isolation, Zugangsdaten, Bedienerautorisierung noch Codex-Kompatibilität. containment_verified, codex_interface_verified und dispatch_enabled bleiben false. Bericht vor Weitergabe prüfen. Fehlende oder unbekannte Voraussetzungen untersuchen, ohne Schutzvorkehrungen zu umgehen. Die oben fixierte Installationsbasis bleibt unverändert.

### Neuerer Entwicklungsquellstand: Schema 7

Die oben fixierte Installationsübung nutzt weiterhin Schema 5. Der neuere Quellstand ergänzt in Bericht-Beobachtungen stdin_requested, stdin_written und stdin_status (Bytezähler und Transportstatus, keine Prompt-Inhalte). Für Altbeobachtungen sind alle drei Felder null (historischer Nachweis fehlt); das unterscheidet sich von ausdrücklichem NOT_REQUESTED. ALL_BYTES_WRITTEN beweist nicht, dass der Empfänger die Daten gelesen oder verstanden hat. Der aktuelle Quellstand speichert zusätzlich interne Aufrufdigests in Schema 7; keine Bedienbefehle zur Aufrufplanung, Freigabe oder Ausführung eingeführt. Eine neue Schema-7-Datenbank meldet bei init schema_version 7. Die fixierte Schema-5-Installation bzw. Schema-6-Software nicht mit Schema-7-Datenbanken mischen: ältere Software verweigert neuere Schemata. Migration erfolgt ausdrücklich über das neuere init und ist derzeit nur für entbehrliche Testdaten vorgesehen; vorher konsistente Sicherung erstellen und prüfen. Kein Downgrade, keine produktive Migration oder Ausführung freigegeben. Die fixierte Installations-/Entfernungsübung bleibt unverändert.

## 9. Wo finde ich weitere Informationen?

- [Projektstatus](../../PROJECT-STATUS.de.md) – tatsächlicher Entwicklungsstand.
- [Roadmap](../../ROADMAP.de.md) – geplante Meilensteine, nicht bereits vorhandene Funktionen.
- [Vorschauinstallation](../operations/PREVIEW-INSTALLATION.de.md) – technische Installationsdetails.
- [Verwaltungs-CLI](../components/sdm/MANAGEMENT-CLI.de.md) – Befehlsdetails.
- [Implementierungsnachweise](../components/sdm/FIRST-INCREMENT.de.md) – bisherige Entwicklertests und Grenzen.
- [Dokumentationsübersicht](../README.de.md) – Architektur, Anforderungen, Sicherheit und Entwicklung.

## 10. Pflege dieses Handbuchs

Dieses Handbuch ist die Einstiegsebene für Anwender, nicht das Lasten-/Pflichtenheft. Neue oder geänderte Bedienfunktionen, Voraussetzungen, Installations- und Entfernungsverfahren, Fehlermeldungen und Einschränkungen sind zusammen mit der Implementierung in beiden Sprachfassungen zu pflegen. Beispiele müssen dem tatsächlich verfügbaren Funktionsumfang entsprechen. Geplante Funktionen bleiben ausdrücklich als solche erkennbar. Vor einer neuen installierbaren Revision sind Beispiele, Befehle und erwartete Ergebnisse zu überprüfen; Ergebnisse von Entwicklertests und unabhängiger Betriebsabnahme getrennt angeben.
