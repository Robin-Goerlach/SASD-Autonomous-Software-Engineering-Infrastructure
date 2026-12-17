# SDM-Verwaltungs-CLI – Entwicklungsvorschau

[English](MANAGEMENT-CLI.md)

Dies ist die erste lokale Verwaltungsschnittstelle, kein betrieblicher SDM-Release. Sie kann keine Aufträge starten, freigeben, abbrechen oder abgleichen. Nur vertrauenswürdige Bediener ohne Root-Rechte, vertrauenswürdigen Quellbaum und private Wegwerf-Entwicklungsdaten nutzen. Keine Zugangsdaten oder Geheimnisse eingeben.

## Aus dem Quellbaum ausprobieren

Aus der Repository-Wurzel mit explizit ausgewähltem Python-Interpreter (getestet Python 3.13.5 unter Linux):

```bash
export PYTHONPATH="$PWD/src"
umask 077
state_dir=$(mktemp -d)
db="$state_dir/state.sqlite"
python3 -m asei.sdm.cli --database "$db" init
```

Der Datenbankpfad muss absolut und kanonisch sein (keine Symlinks), mit privatem Elternverzeichnis und regulärer privater Datei im Eigentum des Bedieners, ohne Hardlinks. Vertrauenswürdige Vorfahrenverzeichnisse wählen; die CLI isoliert keine Prozesse gleicher UID und prüft keine ACLs, Mounts oder Host-Isolation. Bestehende Entwicklungsdatenbanken können durch init migriert werden; Leseoperationen initialisieren oder migrieren nicht. Für einen installierten sdm-Starter siehe [Vorschauinstallation](../../operations/PREVIEW-INSTALLATION.de.md).

Eine synthetische Datei job.json mit genau diesen sieben nichtleeren Zeichenkettenfeldern erstellen (das Beispiel ist weder Freigabe noch überprüfte Git-Revision):

```json
{
  "project_id": "synthetic-project",
  "objective": "Add a pure function",
  "base_commit": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "allowed_scope": "src/example.py",
  "criteria_ref": "test-1",
  "policy_ref": "policy-1",
  "approval_ref": "reference-only"
}
```

```bash
python3 -m asei.sdm.cli --database "$db" submit job.json
python3 -m asei.sdm.cli --database "$db" list
# JOB_ID durch die ausgegebene UUID ersetzen:
python3 -m asei.sdm.cli --database "$db" status JOB_ID
python3 -m asei.sdm.cli --database "$db" report JOB_ID
```

Die JSON-Eingabe muss eine reguläre UTF-8-Datei mit maximal 64 KiB sein; doppelte Schlüssel und unbekannte Felder werden abgewiesen. Nur syntaktische Validierung implementiert. Kein Befehl erteilt Ausführungsberechtigungen.

## Ausgabe und Rückgabecodes

Erfolg: JSON auf stdout, Exit 0. Verweigerung/Fehler: allgemeine Meldung auf stderr, Exit 1. Ungültiger Befehl oder CLI-Argumente: Exit 2. Unbekannter Auftrag in vorhandener gültiger Datenbank: Exit 3. Hilfe ist gewöhnlicher argparse-Text. Berichte enthalten gespeicherten Auftragszustand/-version, Freigabenachweisstatus, Versuchszahl und Beobachtungsmetadaten. RECORDED ist kein Nachweis der Ausführbarkeit; READY ist keine Berechtigung. dispatch_enabled ist stets false. Ein Bericht enthält einen konsistenten Datenbank-Snapshot, keine Prüfung lebender OS-Prozesse. Bezeichner können vertraulich sein; Ausgaben nicht unbedacht veröffentlichen.

## Tests und Grenzen

Ohne Root-Rechte aus der Repository-Wurzel ausführen:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Siehe [Implementierungsnachweise](FIRST-INCREMENT.de.md) für geprüften Umfang und Testergebnisse. Ein privates Installations-/Entfernungsverfahren ist separat dokumentiert; kein Dienst, betrieblicher Dispatcher, echter Codex-Adapter oder externe Isolation in dieser Vorschau. Kein Produktivbetrieb.

Schema 6 ergänzte Bericht-Beobachtungen um stdin_requested, stdin_written und stdin_status; alle NULL für historische Zeilen ohne Transportnachweis. Der Bericht enthält weiterhin keine Prompt-Inhalte und belegt keinen Empfang. Der aktuelle Quellstand Schema 7 speichert zusätzlich interne Aufrufdigests, ohne neue CLI-Befehle. Die ursprüngliche fixierte Installation nutzt Schema 5; Datenbanken zur Programmrevision kompatibel halten und keine Betriebsdaten migrieren.
