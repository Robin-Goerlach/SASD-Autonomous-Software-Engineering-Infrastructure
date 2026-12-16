# Pflichtenheft (Systemanforderungen)

[English](SYSTEM-REQUIREMENTS.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Kandidatenanforderungen
Beobachtbares Systemverhalten ohne Technologiefestlegung. IDs bleiben stabil; Prüfverweise sind anfängliche Zuordnungen zum [Testkatalog](../evaluation/TEST-CATALOG.de.md).

| ID | Bezug | Vorgeschlagene Systemanforderung | Test |
| --- | --- | --- | --- |
| SYS-01 | ST-01 | Job-ID, unveränderliche Spezifikationsrevision, Autorisierung und Zustand vor Ausführung speichern. | EV-01 |
| SYS-02 | ST-01 | Nur Jobs mit erfüllten Abhängigkeiten und gültiger Autorisierung einplanen; illegale Übergänge verhindern. | EV-02, EV-03 |
| SYS-03 | ST-02 | Worker- und Artefaktzustand nach Manager-/Host-Neustart abgleichen; Versuchs-IDs und begrenzte Recovery. | EV-04–06 |
| SYS-04 | ST-02 | Vollständige Checkpoint-Manifeste mit Integrität und Herkunft speichern; inkonsistente Recovery ablehnen. | EV-06, EV-10 |
| SYS-05 | ST-03, ST-06 | Rate-, Quota-, Budget-, Authentifizierungs- und Laufzeitfehler unterscheiden; nicht genehmigte Kosten und Wiederholung verweigern. | EV-07–09, EV-14 |
| SYS-06 | ST-04 | Unabhängige geschützte Prüfungen am identifizierten Kandidaten; kein Erfolg allein per Exit-Status. | EV-11, EV-12 |
| SYS-07 | ST-05 | Anforderungs-, Policy- und Kandidatenrevision plus Nachweis-/Freigabereferenzen erfassen. | EV-17 |
| SYS-08 | ST-07 | Adapterfähigkeiten und nicht unterstützte/unbekannte Werte ausweisen; portable Übergabe erneut prüfen. | EV-10 |
| SYS-09 | ST-08 | Begrenzte Identität, Datei-/Netz-/Credential-Rechte außerhalb des Agenten durchsetzen. | EV-13, EV-18 |
| SYS-10 | ST-09 | Zustand, Abbruch, Pause, Recovery und Eskalation anbieten; Autorisierung widerrufen und erneut prüfen. | EV-15, EV-16 |
| SYS-11 | ST-10 | Lokale Linux-Ausführung und konfigurierte Zeit-/Ressourcenlimits. | EV-14 |
| SYS-12 | ST-11 | Quellrevision, Lizenz, Vergleichsnachweise und Build/Reuse-Entscheidung vor Produktionsimplementierung dokumentieren. | Entscheidungstor Phase 0 |
| SYS-13 | ST-12 | Plattformkontrollen von portabler Orchestrierung und Worker-/Zielidentität trennen. | Architekturreview |
| SYS-14 | ST-13 | Geltende Standards, Anforderungen und Policy versionieren; strukturierte Nachweise exportieren. | EV-17 |
| SYS-15 | ST-04, ST-09 | Abnahme an Kandidat und Kriterienversion binden; bei relevanten Änderungen neu prüfen. | EV-11, EV-12, EV-16 |

## Querschnittsqualität
Dauerhaftigkeit, Fehlerbegrenzung, minimale Rechte, Wartbarkeit, Audit-Integrität, explizite Unbekannt-Zustände und verhältnismäßige Kosten sind verbindlich zu berücksichtigende Entwurfsbelange einschlägiger Operationen. Quantitative Grenzen (Latenz, Speicher, Durchsatz) erst nach Prototypmessungen definieren; keine Garantien in Phase 0.

## Traceability und Abnahme
Jeder Implementierungsvorschlag referenziert SYS-/ST-IDs, Komponente, Policy und Prüfnachweis. Fehlgeschlagene, übersprungene oder nicht schlüssige Pflichtprüfungen blockieren Abnahme. Nur einschlägige Anforderungen prüfen; Ausschlüsse und Eigentümerentscheidungen dokumentieren. Keine Konformitätsbehauptung vor Review und Verifikation.


## Konkretisierung Stufe 1
SYS-Anforderungen umfassen das Gesamtsystem. Das [Lastenheft Stufe 1](STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md) definiert den vorgeschlagenen Erstlieferumfang. Ein eigenes Pflichtenheft Stufe 1 ordnet jeder S1-Anforderung technologieunabhängiges Verhalten und Test zu. SYS-08 verlangt zunächst nur fähigkeitsbezogenen echten Codex plus Mock; anbieterübergreifende Übergabe später. SYS-12 verlangt fokussierte Wiederverwendungsnachweise vor begrenzter Implementierungsentscheidung, kein erschöpfendes Audit. Prioritätskonflikte im Eigentümerreview klären.
