# ASEI-Projektauftrag

[English](PROJECT-CHARTER.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Zweck
ASEI untersucht und entwickelt eine Infrastruktur für kontrollierte, persistente, ressourcenbewusste autonome KI-gestützte Entwicklung. Das Problem ist Kontinuität und Vertrauen über Entwicklungstätigkeiten hinweg, nicht fehlende Codeproduktion. Ursprüngliche Antriebe sind Kontingentunterbrechungen und unzuverlässige eigene Erfolgsmeldungen.

## Beteiligte und Ergebnisse
Der Projekteigentümer steuert Umfang und Autorisierung; Entwickler und Betreiber benötigen sichtbare Aufträge, vorhersehbare Kosten und Recovery; Prüfer brauchen unabhängig reproduzierbare Nachweise; Nutzer der entstehenden Software benötigen verlässliche, wartbare Produkte. Erfolg ist ein demonstrierbarer durchgängiger Workflow, der genehmigte Anforderungen voranbringt und erwartbare Unterbrechungen übersteht, mit begrenzten Kosten und menschlichem Eingriff nach Bedarf.

## Umfang
Erste Forschung und späterer Betrieb unter Linux. SDM ist der bestätigte operative Manager, nicht die gesamte Infrastruktur. Agentenschnittstellen, persistente Jobs, Ressourcenrichtlinien, Recovery, unabhängige Verifikation, Autorisierung und Nachweise gehören dazu. Windows/macOS einschließlich ausgewählter älterer macOS-Versionen sind langfristiges Architekturziel. Eigenes Modelltraining, PIMS-Ersatz, unbegrenzte Selbstmodifikation, nicht autorisierte Releases und Kontingentumgehung sind ausgeschlossen.

## Ergebnisse und Entscheidungstore
Eigentümer bestätigte die Zweistufenstrategie und präzisierte sie am 17.12.2026: Python 3/SQLite, generische Prozesssteuerung und echter Codex ab erstem Vertikalschnitt. UFC erster Pilot; sichere frühe Nutzung vor vollständiger Stufe-1-Abnahme. Kein eigenständiger Mock. Stufe 1 enthält anschließend fake-time-Remote-Tests; Stufe 2 wächst aus gemessener Erfahrung. Fokussierte Reuse-Prüfung, menschliche Auftragsfreigabe und einschlägige Sicherheits-/Nachweistore bleiben. Siehe [ADR-0004](../decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.de.md).

> ASEI soll unsere Entwicklungskapazität vervielfachen, nicht selbst zu ihrem größten Verbraucher werden.

## Grenzen und Erfolg
Menschliche Entscheidungsrechte, ethische Grenzen, Traceability, geschützte Prüfkriterien und verhältnismäßige Infrastruktur erhalten. Erfüllte und abgenommene Anforderungen, Recovery-Erfolg bei dokumentierten Fehlern, verhinderte Regelverstöße, Betreibereingriffe und Ressourcenverbrauch messen. Quantitative Ziele erst nach gemessener Basis definieren; keine erfundenen Leistungsgarantien.

## Governance
Eigentümer genehmigt Umfang, Phasenübergänge, wesentliche Abhängigkeiten, Sicherheitsregeln und Releases. Vorschläge und Entscheidungen in ADRs erfassen. Charter bei veränderten Problemen oder Grenzen überarbeiten, nicht bei jedem Werkzeugwechsel. Auch ein negatives Forschungsergebnis oder die begründete Übernahme vorhandener Software ist ein akzeptables Ergebnis.

Siehe [Prinzipien](ENGINEERING-PHILOSOPHY.de.md), [Roadmap](../../ROADMAP.de.md), [Stakeholder-Anforderungen](../requirements/STAKEHOLDER-REQUIREMENTS.de.md).

## Klarstellung Governance, Portabilität und Lebenszyklus
Autonomie der Ausführung, nicht Zielsetzung. Mensch behält Strategie, Ziele, Features, Anforderungen, Prioritäten, wesentliche Architektur-/Sicherheitsentscheidungen und Release. Anbieteradapter vom Kern trennen; portabler Job-/Nachweiszustand, keine vorausgesetzte Sitzungsportabilität. Schrittweise entwickeln, laufend dokumentieren, Annahmen praktisch prüfen, Korrekturentscheidungen erfassen. Saubere Installation/Entfernung, Datenerhalt, Backup/Restore und spätere Migration sind Lebenszyklusbedarf. Siehe [Implementierungsbriefing](IMPLEMENTATION-BRIEF.de.md) und [Lebenszyklus](../operations/INSTALLATION-LIFECYCLE.de.md). Keine pauschale Implementierungsfreigabe.
