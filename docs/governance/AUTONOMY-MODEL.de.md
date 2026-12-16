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

