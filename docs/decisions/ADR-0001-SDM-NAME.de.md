# ADR-0001: Name Development Manager

[English](ADR-0001-SDM-NAME.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

**Status:** Am 16.12.2026 durch Projekteigentümer bestätigt.

## Kontext
Frühe Gespräche nannten die operative Komponente SASD Development Supervisor (SDS). Auch der bestehende SASD Development Standard verwendet SDS. Zwei Begriffe mit gleicher Abkürzung erschweren Dokumentation, Agentenanweisungen und Traceability. Der Projekteigentümer schlug SASD Development Manager (SDM) vor.

## Alternativen und Entscheidung
Supervisor betont Prozessüberwachung, Controller deterministische Steuerung, Orchestrator Agentenkoordination, Director suggeriert strategische Autorität. Manager umfasst Jobs, Prozesse, Ressourcen, Quotas, Recovery und Orchestrierung, ohne bei ausdrücklich begrenzten Befugnissen strategische Autorität zu implizieren.

**SASD Development Manager (SDM)** als bestätigte Bezeichnung und Verzeichnis docs/components/sdm nutzen. SDS für SASD Development Standard reservieren, außer klar markierten historischen Verweisen. ASEI-Repositoryname und Description erhalten. Prozessüberwachung bleibt Funktion. Aus dem Namen keine neuen Befugnisse oder größeren Umfang ableiten.

## Folgen
Neue Dokumente konsistent aktualisieren; ältere Chatarchive unverändert erhalten und historische Begriffe über Glossar verbinden. Kein ausführbares Kommando, Paketname oder externe Namensfreigabe festgelegt. Nur bei neuem Namenskonflikt oder wesentlicher Umfangsänderung erneut prüfen.

