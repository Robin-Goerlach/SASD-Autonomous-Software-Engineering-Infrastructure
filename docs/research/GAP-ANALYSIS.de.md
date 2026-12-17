# Lückenanalyse und Build-versus-Reuse

[English](GAP-ANALYSIS.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Gegenwärtiges Ergebnis
Keine einzigartige ASEI-Fähigkeit ist reproduzierbar nachgewiesen. Vollständige Neuentwicklung ist noch nicht gerechtfertigt. Erste Hypothese: vorhandene Bausteine mit dünner SDM-Kontrollschicht verbinden; direkte Übernahme kann sich als besser erweisen.

| Hypothese | Erforderlicher Nachweis | Status |
| --- | --- | --- |
| Quota-bewusstes Pausieren/Fortsetzen unterscheidet sich von API-Retry | Anbieterunterstützte Signale und wiederholbarer Erschöpfungs-/Recovery-Test | Offen |
| Portable Agentenübergabe erhält Fortschritt | Derselbe Job mit Artefakt/Kontext übertragen; unabhängige Abnahme | Offen |
| Technisches Negative Trust geht über Prompts hinaus | Grenz- und Widerrufstests an fixierten Revisionen | Offen |
| Durchgängiger Anforderungsnachweis fehlt anderswo | Traceability-Rekonstruktion und geschützte Kriterien testen | Offen |
| Schlanker lokaler SDM senkt Aufwand | Setup, RAM/CPU/Speicher und Bedienaufwand messen | Offen |

## Entscheidungsmaßstab
Direkte Übernahme, Konfiguration, Upstream-Beitrag, Integration, Fork und Neuentwicklung vergleichen. Zwingende Sicherheits-, Autorisierungs- und Nachweisanforderungen dürfen nicht durch attraktive Zusatzfunktionen aufgewogen werden. Aufwand zum Schließen nachgewiesener Lücken gegen Betriebs- und Wartungsaufwand abwägen. Fehlende Messung heißt unbekannt, nicht null Abdeckung.

Je SYS-Anforderung Kandidat/Version, Nachweis, bestanden/teilweise/fehlgeschlagen/unbekannt, Lückenschwere, mögliche Maßnahme, Aufwandsschätzung mit Unsicherheit, Lizenz und Entscheidungsinhaber erfassen. Erfüllt ein Kandidat alle Pflichtkriterien verhältnismäßig, Wiederverwendung bevorzugen. Nur begrenzten Entwicklungsumfang für Restlücken genehmigen, keine automatische Freigabe einer Gesamtplattform.

Siehe [Systemanforderungen](../requirements/SYSTEM-REQUIREMENTS.de.md) und [Evaluierungsmethodik](../evaluation/EVALUATION-METHODOLOGY.de.md).


## Entscheidungsgrenze Stufe 1
Eigentümer bestätigte Zweistufenlieferung. Echter Codex, lokale persistente Queue, Quota-Pause/Resume, sicherer Neustart und geschützte unabhängige Tests priorisieren. C01/C03/C02/C16 zuerst vergleichen; begrenzte Build/Reuse-Entscheidung bei dokumentierten einschlägigen Lücken. Multi-Agenten-Übergabe, breite Workflowfähigkeit und Plattformausbau sind Forschung Stufe 2. Siehe [Lastenheft Stufe 1](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md).

## Erstnutzungsfokus (17.12.2026)
Nicht alle Stufe-1-Lücken vor Erstauftrag evaluieren. Nur unmittelbar benötigten Pfad generischer Prozess/echter Codex/dauerhafter Zustand/Isolation/Prüfung mit vorhandenen Bausteinen vergleichen, Lizenzen/Revisionen/Grenzen erfassen. Python 3/SQLite gewählt. Spätere Quota-/Restore-/Remote-/Zweitadapternachweise folgen UFC-Feedback. Keine Behauptung gelöster Lücken oder notwendiger Neuentwicklung. Siehe [Implementierungsbriefing](../strategy/IMPLEMENTATION-BRIEF.de.md).
