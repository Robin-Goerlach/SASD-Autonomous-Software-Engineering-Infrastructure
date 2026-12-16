# Lastenheft (Stakeholder-Anforderungen)

[English](STAKEHOLDER-REQUIREMENTS.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Status und Prioritäten
Alle folgenden IDs sind vorgeschlagene Basisanforderungen. M = zwingend für die erste einschlägige operative Fähigkeit, H = hohe Priorität nach Grundfunktion, F = Zukunft. Phase 0 untersucht die Passung vor der Implementierungsentscheidung.

| ID | Priorität | Bedarf | Beobachtbarer Erfolg |
| --- | --- | --- | --- |
| ST-01 | M | Begrenzte Entwicklungsarbeit ohne manuelle Dauerüberwachung delegieren. | Autorisierter Job liefert Kandidat und Status. |
| ST-02 | M | Fortschritt nach Unterbrechung erhalten. | Neustart rekonstruiert bekannten Zustand ohne unerlaubte Doppelausführung. |
| ST-03 | M | Befugnisse und Kosten kontrollieren. | Unzulässige Aktionen und erschöpfte Budgets stoppen Arbeit. |
| ST-04 | M | Ergebnisse unabhängig prüfen. | Falsche Erfolgsmeldung scheitert an Abnahme. |
| ST-05 | M | Entwicklung zu genehmigten Anforderungen zurückverfolgen. | Anforderung, Revision, Prüfungen und Entscheidung rekonstruieren. |
| ST-06 | H | Kontingent- und Anbieterunterbrechungen behandeln. | Erschöpfung klassifizieren; pausieren, bedingt fortsetzen. |
| ST-07 | H | Anbieterbindung vermeiden. | Mock- und echte Adapter teilen dokumentierten Vertrag; Unterschiede sichtbar. |
| ST-08 | M | Projekte und Geheimnisse schützen. | Fremdprojekt- und geschützter Speicherzugriff im Test verweigert. |
| ST-09 | M | Menschliche Eingriffsmöglichkeiten erhalten. | Eigentümer kann einsehen, abbrechen, widerrufen oder Eskalationen entscheiden. |
| ST-10 | H | Betriebsaufwand begrenzen. | Lokales Linux-Setup, gemessener Ressourcenbedarf. |
| ST-11 | H | Vorhandene Software bei nachgewiesener Passung nutzen. | Reproduzierbarer Vergleich und begründete Entscheidung. |
| ST-12 | F | Weitere Plattformen und Teams ermöglichen. | Plattform-/Worker-Schnittstellen ohne MVP-Ausweitung entworfen. |
| ST-13 | H | SASD-Standards und Projektwissen integrieren. | Versionierter Anforderungs-, Policy- und Nachweisaustausch ohne PIMS-Duplikat. |

## Abnahme und Änderungssteuerung
Vor Freigabe pro Anforderung Phase, Verantwortlichen, Prüfmethode und objektive Nachweise definieren. Konflikte und Abwägungen zum Eigentümerreview. Änderungen erzeugen neue Baseline; Abnahmekriterien eines aktiven Jobs niemals stillschweigend ändern. Siehe [Pflichtenheft](SYSTEM-REQUIREMENTS.de.md).


## Lieferstufen
Das [Lastenheft Stufe 1](STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md) konkretisiert den langfristigen Bedarf zu einem praktischen lokalen Codex-Pilot. S1-Anforderungen und Abnahmetore bestimmen den vorgeschlagenen Erstlieferumfang; breitere Basis bleibt für Stufe 2. Einzelanforderungen sind Entwürfe.
