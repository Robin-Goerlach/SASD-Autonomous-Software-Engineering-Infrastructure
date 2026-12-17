# Autonomie- und Autorisierungsmodell

[English](AUTONOMY-MODEL.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

| Stufe | Zulässiger Umfang | Voraussetzung |
| --- | --- | --- |
| L0 | Menschlich gesteuerte Arbeit | Normale Projektregeln |
| L1 | KI unterstützt einzeln angeleitete Aufgaben | Mensch prüft Aktion und Ergebnis |
| L2 | SDM führt genehmigte begrenzte Jobs aus | Persistente Freigabe, erzwungene Limits, separate Prüfung |
| L3 | Genehmigte Jobs und begrenzte Korrekturen verketten | Verifizierte Abhängigkeiten, Wiederholungsgrenzen, Eskalation |
| L4 | Planung innerhalb delegierter Grenzen | Validierte Regeldurchsetzung, Widerruf, unabhängige Aufsicht |

L2 ist erstes vorgeschlagenes Betriebsziel. Keine unbegrenzte Stufe.

## Autorisierungslebenszyklus
Autorisierung benennt Akteur, Projekt, Jobrevision, erlaubte Aktionen/Ressourcen, Grenzen, Ablauf, Freigebenden und Nachweis. Vor Ausführung und erneut nach Pause, Übergabe, Revisionsänderung oder Widerruf prüfen. Fehlende, veraltete oder widersprüchliche Autorisierung blockiert. Abbruch muss neue Nebenwirkungen verhindern und autorisierte Worker möglichst sicher beenden; ungeklärte externe Aktionen erfassen.

## Freigabematrix
Eigentümer: Projektumfang, Budgetänderung, Ausnahmen, Policy, Phasenübergang und Release. Delegierter Manager: Scheduling und begrenzte Wiederholungen gemäß Policy. Agent: Implementierung im freigegebenen Arbeitsbereich. Unabhängiger Verifier: Kandidat anhand Kriterien prüfen. Abnahmeinstanz: exakten Kandidaten bei Bedarf freigeben. Keine Komponente autorisiert eigene Rechteausweitung.

Ethik- und Datenschutzgrenzen vor Daten- oder Auftragsübertragung anwenden. Unklare Kriterien oder Befugnisse blockieren und zur Entscheidung vorlegen.


## Strategische, taktische und operative Befugnis
Strategisch vorbehalten: Projekte, Ziele, Features, Anforderungen, Prioritäten, wesentliche Architektur, Ethik, Sicherheit, Budget und Releases. Taktisch: KI darf Zerlegung, Abhängigkeiten, Tests und Lösungen innerhalb genehmigter Arbeitspakete vorschlagen; wesentliche Abweichungen brauchen DR. Operativ: SDM plant Ausführung, überwacht, checkpointet, stellt wieder her und verifiziert genehmigte Arbeit. L4 nur delegierte Planung, nie neue Produktziele. Kein Selbsttraining als Anforderung, keine selbstbestimmte Evolution/Rechteausweitung/automatische Selbstinstallation; ASEI als Projekt nach normalen Regeln mit getrenntem Kandidaten/menschlicher Freigabe. Agent-/Anbieterwahl und Datentransfer brauchen dokumentierte Befugnis. Siehe [Decision Requests](../strategy/IMPLEMENTATION-BRIEF.de.md#decision-requests-dr) und [ADR-0004](../decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.de.md).
