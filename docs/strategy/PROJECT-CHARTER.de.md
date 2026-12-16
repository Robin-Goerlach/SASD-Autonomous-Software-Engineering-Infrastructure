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
Der Eigentümer bestätigte am 16.12.2026 die Zweistufenstrategie: Stufe 1 ist ein kleiner tatsächlich nutzbarer Linux-SDM mit echtem Codex, persistenter Queue, Quota-Behandlung, Recovery, CLI und unabhängigen Tests. Mock-Agent ist Zwischenmeilenstein, keine Stufe-1-Abnahme. Stufe 2 erweitert ASEI aus praktischen Erfahrungen. Fokussierte Wiederverwendungsforschung geht einer begrenzten Eigentümerentscheidung zur Implementierung voraus; kein vollständiges Audit aller Kandidaten erforderlich. Sicherheit, menschliche Kontrolle und unabhängige Verifikation bleiben Betriebsvoraussetzungen. [Lastenheft Stufe 1](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md). Der übrige Charter und Einzelanforderungen bleiben Reviewentwürfe; keine Implementierungsfreigabe.

> ASEI soll unsere Entwicklungskapazität vervielfachen, nicht selbst zu ihrem größten Verbraucher werden.

## Grenzen und Erfolg
Menschliche Entscheidungsrechte, ethische Grenzen, Traceability, geschützte Prüfkriterien und verhältnismäßige Infrastruktur erhalten. Erfüllte und abgenommene Anforderungen, Recovery-Erfolg bei dokumentierten Fehlern, verhinderte Regelverstöße, Betreibereingriffe und Ressourcenverbrauch messen. Quantitative Ziele erst nach gemessener Basis definieren; keine erfundenen Leistungsgarantien.

## Governance
Eigentümer genehmigt Umfang, Phasenübergänge, wesentliche Abhängigkeiten, Sicherheitsregeln und Releases. Vorschläge und Entscheidungen in ADRs erfassen. Charter bei veränderten Problemen oder Grenzen überarbeiten, nicht bei jedem Werkzeugwechsel. Auch ein negatives Forschungsergebnis oder die begründete Übernahme vorhandener Software ist ein akzeptables Ergebnis.

Siehe [Prinzipien](ENGINEERING-PHILOSOPHY.de.md), [Roadmap](../../ROADMAP.de.md), [Stakeholder-Anforderungen](../requirements/STAKEHOLDER-REQUIREMENTS.de.md).
