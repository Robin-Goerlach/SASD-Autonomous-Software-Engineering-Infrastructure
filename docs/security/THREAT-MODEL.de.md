# Anfängliches Bedrohungsmodell

[English](THREAT-MODEL.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Annahmen
Agent, Kandidatencode, Repositorytext, Issues und externe Werkzeugergebnisse können fehlerhaft oder feindlich sein. Host, privilegierte Administratoren, Anbieterinfrastruktur und Lieferkette sind getrennte Vertrauensannahmen; keine Architektur schützt gegen jeden kompromittierten Root oder Kernel. Akzeptable Restrisiken vor Betrieb definieren.

| ID | Bedrohung | Kandidatenkontrolle | Test |
| --- | --- | --- | --- |
| T01 | Prompt Injection in Repository oder Issue | Inhalte als Daten behandeln, Policy extern durchsetzen | EV-13 |
| T02 | Falsche Fertigmeldung oder Testmanipulation | Geschützte Kriterien; unabhängige Kandidatenprüfung | EV-11, EV-12 |
| T03 | Fremdprojektzugriff oder Geheimnisoffenlegung | Begrenzte Identität, Mounts, Netz und Credentials | EV-13, EV-18 |
| T04 | Unkontrollierte Prozesse oder Kosten | Externe Limits, Budgets, begrenzte Wiederholungen | EV-14, EV-15 |
| T05 | Zustandskorruption oder Doppelausführung nach Absturz | Transaktionen, Manifeste, Nebenwirkungsabgleich | EV-04–06 |
| T06 | Veraltete Freigabe oder veränderter Kandidat | Versionsgebundene Autorisierung und Widerruf | EV-16 |
| T07 | Schädliche Abhängigkeit/Build | Eingaben möglichst fixieren, Build isolieren, Herkunft prüfen | Verifikationsplan |
| T08 | Audit-Löschung oder Manipulation | Geschützter append-orientierter Speicher, Integritätsprüfung, Backup | EV-17 |
| T09 | Agent ändert Kontrollschicht | Getrennte Identität und Deploymentpfad | EV-13 |
| T10 | Unerlaubte Übertragung an anderen Anbieter | Datenklassifikation und erneute Autorisierung | EV-10 |
| T11 | Projekt-Runtime kontaminiert Kontrollinterpreter/Prozessumgebung | Absoluter geschützter Interpreter, explizite Umgebung/Identität, Driftprüfung | EV-25 |
| T12 | Uninstall löscht fremde Daten/folgt bösartigem Symlink | Besitzmanifest, geprüfter Dry-run, no-follow, Datenerhalt | EV-19, EV-20 |
| T13 | Migrierte Queue auf zwei Hosts aktiv oder Backup beschädigt | Exklusiver Cutover, Integrität/Restore/Abgleich, Neuanmeldung | EV-21 |
| T14 | Remotehost-/CI-Ergebnis passt nicht zum Kandidat | Zielauth, Digest/geschützte Kriterien, Unklarheit bei Disconnect | EV-23 |
| T15 | Adapter vergibt zu viele Rechte/beliebigen Befehl | Vertrauenswürdige Registry, Fähigkeitsprüfung, externe Policy | EV-22, EV-26 |

## Review
Angreiferfähigkeiten, Schutzgut, Grenze, Maßnahmen, Nachweise, Wahrscheinlichkeit/Auswirkung und Restrisiko erfassen. Nur autorisierte synthetische Umgebungen testen. Vorfallsreaktion: betroffene Jobs stoppen, redigierte Nachweise sichern, Credentials widerrufen, Umfang prüfen, verifizierte Basis wiederherstellen und Neustart autorisieren. Keine Live-Sicherheitstests impliziert.

