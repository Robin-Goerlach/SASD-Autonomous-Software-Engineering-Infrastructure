# Projektstatus

[English](PROJECT-STATUS.md)

**Basisstand:** 17. Dezember 2026 · Strategie geklärt; begrenzte Implementierung begonnen. SQLite-Auftragsregistrierung und dauerhafte Versuchsabsicht mit Entwicklertestnachweisen; keine Betriebsverifikation.

| Bereich | Zustand | Nachweis / nächster Schritt |
| --- | --- | --- |
| Repository | Initialisiert | README, MIT-Lizenz und anfängliche Dokumentationsbasis |
| Mission und Umfang | Arbeitsgrundlage | Charter und Prinzipien; Eigentümerreview offen |
| SDM-Name | Bestätigt | ADR-0001; SDS historisch im Glossar |
| Zweistufenstrategie | Bestätigt | Stufe 1 real nutzbarer Codex-SDM; Stufe 2 erfahrungsbasiert |
| Kandidatensichtung | Ansätze identifiziert | Revisionen fixieren und Quellenaussagen prüfen |
| Evaluierung | Testentwurf | Keine Kandidatenausführungen erfasst |
| Anforderungen | Entwurf | Prioritäten und Abnahmekriterien prüfen |
| Architektur | Konzeptionell | Alternativen vergleichen; keine Implementierung ausgewählt |
| Implementierung | Begonnen (Teil M01) | JobStore, dauerhafte Versuchsabsicht, Recovery-Sperre, begrenzte Freigaben, Kindprozessausführung, dauerhafte Prozessbeobachtungen, lokaler Abbruch, Verwaltungs-CLI, getestete private Vorschauinstallation/-entfernung und 68 zuvor dokumentierte Entwicklertests; lesende Referenzhost-Prüfung mit sieben gezielten Tests, Offline-Parser für Codex-JSONL-Beobachtungen sowie begrenzter nichtblockierender stdin-Transport; persistente stdin-Metadaten, Offline-Codex-Aufrufplanung/-Bewertung und dauerhafte Aufrufbindung (Schema 7); lesende Laufzeitdatei-Integritätsprüfung; 129 Testfälle, 12 neue Tests im jüngsten gezielten Lauf bestanden (104/104 im vorherigen Regressionstest); kein integrierter Dispatch oder echter Agent |
| Sicherheit/Verifikation | Strategieentwürfe | Keine validierte Grenze oder operative Abnahme |
| Releases | Keine behauptet | Kein Release autorisiert |

Erster Implementierungsnachweis: [Auftragsregistrierung](docs/components/sdm/FIRST-INCREMENT.de.md).

Nächste Schritte: Referenzhost-Bericht erfassen und [DR-0003](docs/decisions/DR-0003-REFERENCE-HOST-CONTAINMENT.de.md) klären. [Implementierungsbriefing](docs/strategy/IMPLEMENTATION-BRIEF.de.md) prüfen, tatsächlichen Host/Codex-Schnittstelle untersuchen, unmittelbare DRs klären, M01+M02-Auftrag freigeben, realen Schnitt implementieren und vor UFC verifizieren. Keine Betriebsbereitschaft behauptet. Python 3/SQLite gewählt; konkrete Isolation, Paket/Dienst und Anbieterfähigkeiten offen.

Python 3 und SQLite gewählt; Linux zuerst (Rocky/Alma, openSUSE, Debian/Ubuntu, noch nicht getestet). Generische Prozessüberwachung und Anbieteradapter getrennt; echter Codex ab erstem Vertikalschnitt, kein eigenständiger Mock-Meilenstein. UFC erster Entwicklungspilot; fake-time spätere Remote-Testreferenz. Stufe 1 in nutzbaren Iterationen liefern; vor sicherer Erstnutzung nicht alle Stufe-1-Funktionen abwarten. Strategie, Features, Anforderungen und Release bleiben menschlich. Frühe reale Nutzung überprüft Architektur; wartbarer Code, zweisprachige Doku, Tests, Installation und saubere Entfernung ab einschlägiger Erstiteration. [ADR-0004](docs/decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.de.md).
