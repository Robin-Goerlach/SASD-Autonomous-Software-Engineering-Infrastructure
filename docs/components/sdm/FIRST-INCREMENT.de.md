# Erster Implementierungsschritt – Auftragsregistrierung

[English](FIRST-INCREMENT.md)

Datum: 17.12.2026. Teilgrundlage für M01; keine Abnahme M01+M02, kein installierbares oder betriebsbereites ASEI.

## Umfang
Der anbieterunabhängige Python-JobStore initialisiert eine versionierte SQLite-Datenbank und erfasst anfängliche Auftragsspezifikationen in CREATED. Er stellt eindeutige UUIDs, UTC-Zeitstempel, parametrisiertes SQL, explizite Transaktionen, deterministische JSON-Snapshots und lesende Abfragen bereit. SQLite application_id unterscheidet ASEI-Daten von fremden Datenbanken; user_version kennzeichnet das Schema. Die Initialisierung verweigert nichtleere unversionierte Datenbanken oder unbekannte Anwendungs-/Schemaversionen. Reguläre Registrierung und Abfragen erzeugen keine fehlenden Datenbanken.

Erforderliche Zeichenkettenfelder sind project_id, objective, base_commit, allowed_scope, criteria_ref, policy_ref und approval_ref. Sie werden syntaktisch auf nichtleere Werte geprüft, nicht semantisch validiert. Eine Freigabereferenz ist keine Autorisierung. Anfängliche Spezifikationen haben Revision 1 und keine Änderungsoperation; dies ist Unveränderlichkeit auf API-Ebene, kein Schutz gegen direkte Datenbankmanipulation. Dieses Modul kann keine Agenten oder Prozesse starten.

## Entwicklertests
Aus der Repository-Wurzel mit explizit gewähltem Python-Interpreter:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m unittest discover -s tests -v

Neun Tests bestanden in einer temporären lokalen Linux-Ausführungsumgebung mit Python 3.13.5 und SQLite 3.46.1 unter Verwendung echter temporärer SQLite-Dateien. Keine Fremdabhängigkeiten, Anbieterzugangsdaten oder echten Agenten verwendet. Dies sind Entwicklertests, keine unabhängige Betriebsverifikation. Andere Distributionen/Python-Versionen sind nicht getestet. Paketierung und Installationsverfahren sind noch nicht vorhanden.

## Grenzen und nächster Schritt
Nur Teilgrundlage für SYS-01/SDM-01 und S1-02; keine Anforderung oder Abnahme vollständig als bestanden erklärt. Der Datenbankpfad muss vertrauenswürdig und im Besitz des Managers sein; Rechteerzwingung, Backup/Restore, Größenbegrenzung, vollständiges Auftragsmodell und Autorisierungsprüfung fehlen noch. Keine Geheimnisse in Spezifikationen ablegen. Bibliothek nicht für unzuverlässige Aufrufer freigeben. Schemaversion 1 ist ein anfängliches Implementierungsdetail und vor Verwendung von Betriebsdaten zu prüfen; spätere inkompatible Änderungen benötigen explizite Migration oder Verweigerung. Keine Produktivdaten. Als Nächstes: einschlägige Zustandsübergänge prüfen, dauerhafte Versuchsabsicht und sicher sperrenden Abgleich ergänzen, dann nach entsprechenden Entscheidungen und Host-Prüfungen generischen Executor und echten Codex-Adapter implementieren. Keine reale Ausführung vor bestandenen einschlägigen Kontrollen.

## Zweiter Implementierungsschritt – dauerhafte Versuchsabsicht (17.12.2026)

Schema 2 ergänzt eine Auftragszustandsversion und eine Versuchstabelle. Die Initialisierung migriert Schema 1 transaktional und erhält Auftrags-IDs und Spezifikationen. Der interne AttemptStore reserviert genau einen ungeklärten Versuch global in einer Datenbank-Schreibtransaktion, ausschließlich für einen READY-Auftrag mit erwarteter Zustandsversion. Er erfasst Auftrags-/Spezifikationsidentität, Adapter, Akteur und UTC-Zeit. READY bleibt bis zur tatsächlichen Startbeobachtung unverändert; seine Version steigt. Erneutes Öffnen erhält die Sperre. Ein Aufrufer, der exklusiven Managerbesitz festgestellt hat, darf RECOVERY_REQUIRED mit Akteur, Begründung und Zeit erfassen; Wiederholungen erhalten den ursprünglichen Recovery-Nachweis und lösen die Sperre nicht.

Bewusst unvollständig: kein produktiver Übergang nach READY, keine Autorisierungsprüfung, kein Workerstart, keine Beobachtung der Prozessidentität, keine Ergebniserfassung, automatische Absturzerkennung, Abstimmung oder Freigabe der Sperre. Nur Test-Fixtures setzen READY in temporären Datenbanken. Das Schema erlaubt derzeit nur einen Versuch, da alle darstellbaren Versuche ungeklärt sind; eine spätere Migration muss abgeschlossene Ergebnisse ergänzen, bevor wiederholte Ausführung möglich ist. Im Betrieb keine Datenbankzeilen manuell bearbeiten. Datenbank und Aufrufer müssen vertrauenswürdig bleiben. Keine Installation oder Verwendung mit Betriebsdaten freigegeben.

Entwicklertestbefehl wie oben: alle 16 Tests bestanden (9 bisherige, 7 neue) unter lokal isoliertem Linux/Python 3.13.5, 0,149 s. Neue Prüfungen betreffen Migration, Verweigerung bei CREATED und veralteten Versionen, persistente Absicht, globale Sperre und konkurrierende Schreiber, persistente Recovery sowie unbekannte Versuche. Dies sind Persistenztests, kein Nachweis der Prozesswiederherstellung oder unabhängiger Betriebsabnahme. Als Nächstes: Autorisierungs-/Zustandsübergangsvertrag und beobachtete Prozessergebnisse, anschließend generischer Executor mit durchgesetzten Sicherheitsgrenzen. Die vollständige Zustandsmaschine bleibt Entwurf.
