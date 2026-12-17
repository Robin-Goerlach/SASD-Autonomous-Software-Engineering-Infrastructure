# Entwicklungsphilosophie

[English](ENGINEERING-PHILOSOPHY.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

> Autonomie erweitern, ohne Kontrolle, Verantwortung und Nachvollziehbarkeit aufzugeben.

| ID | Prinzip und Entwurfsfolge | Abzulehnendes Gegenbeispiel |
| --- | --- | --- |
| P01 | Human Governance: Autorisierung begrenzt, widerrufbar und entscheidungsbezogen. | Agent erteilt sich Merge-Rechte. |
| P02 | Unabhängige Verifikation: Kriterien schützen, exakten Kandidaten separat prüfen. | Entwickler meldet Erfolg nach Teständerung. |
| P03 | Negative Trust: begrenztes Vertrauen aus aktuellen Nachweisen, bei Änderungen neu prüfen. | Jeder Datei eines freigegebenen Repos vertrauen. |
| P04 | Persistenz: Zustand außerhalb flüchtiger Sitzungen, transaktionale Übergänge. | Chat als einziger Fortschrittsnachweis. |
| P05 | Wiederherstellung: tatsächlichen Zustand und Nebenwirkungen vor begrenzter Wiederholung abgleichen. | Teilweise ausgeführte Operation blind wiederholen. |
| P06 | Nachweise: Abnahmebehauptungen mit Anforderungen und Artefakten verbinden. | Erfolg anhand erzeugter Codezeilen messen. |
| P07 | Agentenunabhängigkeit: Fähigkeitsunterschiede offenlegen, portable Artefakte. | Kontingentabfrage und Sitzungsfortsetzung immer voraussetzen. |
| P08 | Ressourcenbewusstsein: Ausführung, Budget und Wiederholungen begrenzen; Verschwendung messen. | Nach Erschöpfung endlos wiederholen. |
| P09 | Ethik: projektspezifische Grenzen anwenden, offene Konflikte prüfen. | Technische Machbarkeit als Freigabe verstehen. |
| P10 | Evolution: vorhandene Fähigkeiten nutzen, Komplexität erst bei gemessenem Bedarf. | Cluster vor nachgewiesenem lokalem Job bauen. |

## Strategischer Kapazitätsgrundsatz (bestätigt)

**ASEI soll unsere Entwicklungskapazität vervielfachen, nicht selbst zu ihrem größten Verbraucher werden.** Nutzen gegen Entwicklungs-, Betriebs- und Wartungsaufwand abwägen. Nicht notwendige Funktionen auf Stufe 2 verschieben; Sicherheit, unabhängige Verifikation und menschliche Kontrolle bleiben Mindestbedingungen.

## Anwendung
Prinzipien als Reviewfragen zu Anforderungen, ADRs und Testplänen verwenden. Konflikte (etwa Kontinuität gegen widerrufene Autorisierung) zugunsten Sicherheit und expliziter Befugnisse auflösen, nicht zugunsten unterbrechungsfreien Betriebs. Konkurrierende Ziele, Alternativen und Nachweise erfassen. Keine Sprache, Datenbank oder Anbieter vorschreiben.

Fünf Merksätze: Autonomie wird delegiert, nicht vorausgesetzt. Vertrauen wird durch Nachweise erworben. Ausführung ist keine Verifikation. Unterbrechung darf nicht zwangsläufig Fortschrittsverlust bedeuten. Fertigstellung muss nachgewiesen und darf nicht bloß behauptet werden.


## Fünf strategische Leitmotive (bestätigt 17.12.2026)
MOTO-01–05 ergänzen die bisherigen P01–P10, ohne deren IDs umzunummerieren.

| ID | Leitmotiv | Praktische Prüffrage |
| --- | --- | --- |
| MOTO-01 | Autonomie erweitern, ohne Kontrolle, Verantwortung und Nachvollziehbarkeit aufzugeben. | Befugnis und Nachweise außerhalb des Agenten durchgesetzt? |
| MOTO-02 | ASEI soll unsere Entwicklungskapazität vervielfachen, nicht selbst zu ihrem größten Verbraucher werden. | Rechtfertigt Nutzen Entwicklungs-, Betriebs-, Wartungsaufwand? |
| MOTO-03 | Autonomie der Ausführung, nicht Autonomie der Zielsetzung. | Jede Aktion aus menschlich genehmigtem Ziel; Strategie/Features/Anforderungen vorbehalten? |
| MOTO-04 | Schrittweise entwickeln, nicht provisorisch. | Kleine reale Iteration als wartbare Grundlage mit Tests und zweisprachiger Doku statt Wegwerfprodukt? |
| MOTO-05 | Architekturannahmen durch frühzeitige praktische Nutzung überprüfen. | Welche Annahme prüfen UFC/fake-time, was zeigt Evidenz, was ändern? |

Anbieterunabhängigkeit (P07): Anbieter-/Modell-/Agentenprotokoll, Anmeldung, Sitzungen, Ereignisse und Quota-Semantik hinter austauschbaren dokumentierten Schnittstellen kapseln. Portabilität nicht mit gleichen Fähigkeiten verwechseln. Zuerst Codex, später zweiter echter Adapter zum Nachweis der Grenze; keine vorzeitige Multi-Provider-Plattform. Lebenszyklus (P04/P05/P10): sauber installieren, betreiben, aktualisieren, sichern, migrieren und entfernen; gemeinsame Ressourcen schützen. Feedback: erwarteten Nutzen und tatsächlichen manuellen Aufwand, Unterbrechungen, falsche Annahmen und abgenommene Jobs erfassen; Anforderungen/ADRs mit Eigentümer anpassen statt Fehlinvestitionen verteidigen. Frühe Nutzung erlaubt keine schwächeren Schutzmaßnahmen. Siehe [ADR-0004](../decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.de.md).
