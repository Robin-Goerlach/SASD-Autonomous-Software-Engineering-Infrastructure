# SDM-Anforderungen

[English](REQUIREMENTS.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

| ID | Bezug | Vorgeschlagene Anforderung |
| --- | --- | --- |
| SDM-01 | SYS-01 | Unveränderliche Jobspezifikation vor Start validieren und speichern. |
| SDM-02 | SYS-02 | Nur geeignete autorisierte Jobs einplanen; Abhängigkeiten und Parallelität durchsetzen. |
| SDM-03 | SYS-03 | Eindeutigen Versuch und beobachtbare Workeridentität erfassen; nach Neustart abgleichen. |
| SDM-04 | SYS-04 | Verifizierten vollständigen Checkpoint erfassen; letzten gültigen Datensatz bei Fehler erhalten. |
| SDM-05 | SYS-05 | Anbieter-/lokale Fehler klassifizieren und Retry-/Ressourcenbudgets erzwingen. |
| SDM-06 | SYS-06, SYS-15 | Unabhängige artefaktgebundene Prüfung anfordern; keine Selbstabnahme. |
| SDM-07 | SYS-07 | Auditierbare Übergänge mit Akteur, Grund, Revision und Nachweis speichern. |
| SDM-08 | SYS-08 | Fähigkeitsbezogenen Adapter nutzen; Übergabe erst nach Kompatibilität und Autorisierung. |
| SDM-09 | SYS-09 | Isolierten Arbeitsbereich anfordern und Policy extern durchsetzen. |
| SDM-10 | SYS-10 | Einsehen, pausieren, abbrechen, eskalieren und Autorisierung neu prüfen. |
| SDM-11 | SYS-11 | Laufzeit, lokale Ressourcen und verfügbare Quotas beobachten; unbekannt markieren. |
| SDM-12 | SYS-14 | Strukturierte Zustands-/Nachweisdaten exportieren ohne Projektwissensduplikat. |

## Nichtziele
Keine beliebige Shell als öffentliche Schnittstelle, autonome Rechteausweitung, automatische Merges/Releases, Produktion in Phase 0 oder zwingend verteilte Infrastruktur. Pro Anforderung Testzuordnung der übergeordneten Systemanforderung verwenden; genaue Abnahme hängt von gewählter Implementierung ab.


## Erstlieferumfang
Das [Lastenheft Stufe 1](../../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md) konkretisiert die langfristige Komponentenbasis. SDM-08 verlangt zunächst nur echten Codex über generische Prozesssteuerung, Test-Doubles nur Fixtures, nicht mehrere echte Anbieter. SDM-05 enthält Quota-Warten und konservative Fortsetzung bei unbekannter Zulässigkeit. Pilot benötigt unabhängige Prüfungen und menschliches Review. Spätere Funktionen nur bei ausdrücklicher Freigabe vorziehen.

## Ergänzender Umfang
SDM-13 (SYS-16): generische Prozess-API anbieterunabhängig; Adapterfähigkeiten und Eventnormalisierung. SDM-14 (SYS-17): explizite Runtime/Umgebung; Versionsdrift erkennen. SDM-15 (SYS-20): blockierenden DR persistent anzeigen, keine unautorisierte Fortsetzung. SDM-16 (SYS-19): Dispatch bei Import/unklarer Recovery gesperrt; exklusiver Besitz. Erste reale UFC-Nutzung nach begrenzten Toren, nicht vollständiger Stufe 1. Siehe [Implementierungsbriefing](../../strategy/IMPLEMENTATION-BRIEF.de.md).
