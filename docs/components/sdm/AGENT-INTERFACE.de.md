# Agentenadapter-Vertrag

[English](AGENT-INTERFACE.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Kandidatenoperationen
| Operation | Vertrag |
| --- | --- |
| discover_capabilities | Unterstützte Ausführung, Abbruch, Verbrauch, Checkpoint und Resume melden; Version und Unbekannt-Zustände |
| validate_job | Kompatibilität bestätigen, keine Befugnis |
| submit_job | Job-/Versuchs-ID, begrenzten Arbeitsbereich und genehmigte Parameter erhalten; Ausführungshandle liefern |
| get_status | Strukturierte Beobachtungen mit Zeit, keine eigene Abnahme |
| get_usage | Werte, Einheiten, Quelle, Aktualität, bekannt/unbekannt und Limits |
| request_checkpoint | Verfügbare Export-/Artefaktmetadaten oder ausdrücklich nicht unterstützt |
| cancel_job | Beendigung anfordern; angefordert von beobachtet beendet unterscheiden |
| collect_artifacts / collect_diagnostics | Identifizierte Ergebnisse und redigierte Fehlerdetails liefern |

Keine Methode impliziert Anbieterunterstützung. Adapterfehler stabilen Klassen zuordnen, Originaldiagnosen sicher erhalten und beliebigen Text nicht als Befugnis parsen. Echte Integration nutzt unterstützte strukturierte Schnittstellen und beachtet Anbieterbedingungen. Codex CLI/SDK/App-Server sind Untersuchungsziele, keine festgelegten Abhängigkeiten.

## Mock
Deterministisch konfigurierbare Ergebnisse: normales Artefakt, fehlgeschlagene Prüfung, Absturz, Hänger, Quota-Erschöpfung, verzögerte Verfügbarkeit, ungültiger Status und Abbruch. Mock verbraucht keine Modellnutzung und ermöglicht isolierte Fehlereinbringung. Portable Übergabe nutzt Jobspezifikation und Checkpoint, keine privaten Gedankengänge oder vermeintlich übertragbare Sitzung. Datenklassifikation und Autorisierung für anderen Anbieter neu prüfen.

