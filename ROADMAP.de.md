# Strategische Roadmap

[English](ROADMAP.md)

Aktualisiert 17.12.2026 · iterative Produktlieferung, keine Release-Termine. [ADR-0004](docs/decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.de.md).

> ASEI soll unsere Entwicklungskapazität vervielfachen, nicht selbst zu ihrem größten Verbraucher werden.

Python 3 und SQLite gewählt; Linux zuerst (Rocky/Alma, openSUSE, Debian/Ubuntu, noch nicht getestet). Generische Prozessüberwachung und Anbieteradapter getrennt; echter Codex ab erstem Vertikalschnitt, kein eigenständiger Mock-Meilenstein. UFC erster Entwicklungspilot; fake-time spätere Remote-Testreferenz. Stufe 1 in nutzbaren Iterationen liefern; vor sicherer Erstnutzung nicht alle Stufe-1-Funktionen abwarten. Strategie, Features, Anforderungen und Release bleiben menschlich. Frühe reale Nutzung überprüft Architektur; wartbarer Code, zweisprachige Doku, Tests, Installation und saubere Entfernung ab einschlägiger Erstiteration.

| Meilenstein | Ergebnis | Tor |
| --- | --- | --- |
| M00 | Fokussierte Host-/Schnittstellen-/Reuse-Prüfung; begrenzter Auftrag | Eigentümer genehmigt wesentliche DRs und Umfang |
| M01 + M02 | Generische Prozessschnittstelle plus echter Codex; SQLite-Absicht/Ergebnis, Basis-CLI, geschützte Checks, Installation/Entfernung | Realer harmloser genehmigter Auftrag; externe Limits, Abbruch, Isolation und Nachweise verifiziert |
| Erste UFC-Nutzung | Begrenzter risikoarmer realer UFC-Auftrag | Einschlägige Kontrollen unabhängig verifiziert, Eigentümer genehmigt; keine realen Datenträger |
| M03 | Dauerhafte Queue, Status und Neustartabgleich | Kein Doppelstart/Start bei unbekanntem Worker |
| M04 | Quota-Klassifikation, Warten und Ressourcenpolicy | Unbekannt explizit, keine Quota-Umgehung |
| M05 | Checkpoint, sicheres Resume, Backup/Restore | Integritäts-/Recoverytests |
| M06 | Unabhängige lokale Builds/Tests und Berichte ausbauen | Exakter Kandidat, geschützte Kriterien, menschliches Review |
| M07 | Remote-Tests (SSH vorgeschlagen), fake-time-Referenz | Begrenztes Ziel, verifiziertes Artefakt, Abbruch und Ergebnisherkunft |
| M08–M09 | Zielprofile und Testmatrix | Reproduzierbare Zielmetadaten und Nachweise je Ziel |
| Stufe 2 | Messbasierter Ausbau, zweiter echter Adapter (Claude-Beispiel), portable Übergabe, reichere Workflows | Anbieterunabhängigkeit nachgewiesen; Eigentümerentscheidungen |

M-Nummern vorgeschlagene Planungskennungen, keine Versionen. Nach Abhängigkeiten teilen/umordnen; einschlägige Schutzmaßnahmen vor realer Nutzung. Vollständige Stufe-1-Abnahme getrennt von früher UFC-Nutzung. Mocks nur Testfixtures. Uninstall ab erster installierbarer Iteration dokumentieren; Migrations-/Rollbackautomation bei Bedarf. Zurückgestellt: vollständiges Toolchain-Provisioning, Datenbankserverkonzept, GUI, Cluster/HA, Windows/macOS, PIMS-Integration; keine autonomen Releases oder strategische Planung. Vorhandene CI/CD ergänzt Remote-Tests. Feedback und falsche Annahmen fließen in Anforderungen/ADRs zurück.

Siehe [Implementierungsbriefing](docs/strategy/IMPLEMENTATION-BRIEF.de.md), [Lastenheft Stufe 1](docs/requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md), [Lebenszyklus](docs/operations/INSTALLATION-LIFECYCLE.de.md).
