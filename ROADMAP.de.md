# Strategische Roadmap

[English](ROADMAP.md)

Bestätigte Zweistufenstrategie · 16.12.2026. Meilensteine, keine Release-Termine.

> ASEI soll unsere Entwicklungskapazität vervielfachen, nicht selbst zu ihrem größten Verbraucher werden.

Der Eigentümer bestätigte am 16.12.2026 die Zweistufenstrategie: Stufe 1 ist ein kleiner tatsächlich nutzbarer Linux-SDM mit echtem Codex, persistenter Queue, Quota-Behandlung, Recovery, CLI und unabhängigen Tests. Mock-Agent ist Zwischenmeilenstein, keine Stufe-1-Abnahme. Stufe 2 erweitert ASEI aus praktischen Erfahrungen. Fokussierte Wiederverwendungsforschung geht einer begrenzten Eigentümerentscheidung zur Implementierung voraus; kein vollständiges Audit aller Kandidaten erforderlich. Sicherheit, menschliche Kontrolle und unabhängige Verifikation bleiben Betriebsvoraussetzungen.

| Stufe | Meilenstein | Abschlusskriterium |
| --- | --- | --- |
| 1 | A – Fokussierte Phase 0 | Lastenheft, priorisierte Kandidaten/Codex-Schnittstelle, gezielte Lückenanalyse, begrenzte Build/Reuse-Entscheidung durch Eigentümer |
| 1 | B – Mock-Vertikalschnitt | Persistenter Lebenszyklus, CLI, kontrollierte Ausführung, Recovery und unabhängige Labortests |
| 1 | C – Echter Codex | Unterstützter Adapter, strukturierte Ereignisse, Quota-Pause/Resume, geprüfte Isolation und Limits |
| 1 | D – Praxispilot | Realer risikoarmer SASD-Job, unabhängige Prüfung, menschliches Review, Betriebsdoku, Nutzenmessung und Eigentümerabnahme |
| 2 | Ausbau | Weitere Agenten, portable Übergabe, komplexe Workflows, erweiterte Governance, Integrationen und Plattformen bei belegtem Bedarf |

Phase 0 bereitet Stufe 1 vor, keine separate langwierige Produktstufe. GUI, Kubernetes, HA, Windows/macOS, Selbstmodifikation und automatische Releases zurückstellen. Stufe 2 aus gemessener Erfahrung konkretisieren. Siehe [Lastenheft Stufe 1](docs/requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md) und [Vergleichsdossier](docs/research/COMPARABLE-REPOSITORIES.de.md).
