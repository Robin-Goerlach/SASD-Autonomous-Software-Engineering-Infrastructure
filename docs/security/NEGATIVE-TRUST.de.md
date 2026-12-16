# Negative Trust in ASEI

[English](NEGATIVE-TRUST.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

Vertrauen beginnt als nicht etabliert. Es ist keine dauerhafte Eigenschaft eines Anbieters, Agenten oder Repositories. Vertrauensgewährung ist eine begrenzte Entscheidung anhand zuordenbarer Nachweise, Identität, Umfang, Gültigkeitsdauer und Policy. Fehlender Nachweis beweist keine Böswilligkeit, erteilt aber keine Befugnis.

## Lebenszyklus
1. Identität und erforderliche Fähigkeiten feststellen; Daten und Aktionsrisiko klassifizieren.
2. Aktuelle Nachweise sammeln (freigegebene Revision, Umgebungsattestierung oder gemessene Kontrollen nach Bedarf).
3. Policy auswerten und kleinstmögliche Befugnis für definiertes Intervall gewähren.
4. Relevante Beobachtungen überwachen; bei Revisions-, Identitäts-, Umgebungs- oder Policy-Änderung neu bewerten.
5. Vertrauen bei Zeitablauf, Verstoß oder Unklarheit ablaufen lassen/widerrufen; weitere Aktionen stoppen und offene Arbeit abgleichen.
6. Vertrauen nur durch neue Nachweise und autorisierte Entscheidung wieder aufbauen.

## Durchsetzung
Vertrauens- und Policy-Daten von agentengesteuerten Dateien trennen. Unabhängig geprüfte Artefakte, begrenzte OS-Identitäten, Credentials und explizite Autorisierung einsetzen. Bestandener Test erhöht Vertrauen nur in eine bestimmte Eigenschaft, erteilt keine pauschalen Rechte. Zeitlicher Vertrauensverfall ist vorgeschlagener Policy-Mechanismus; genaue Dauer benötigt Bedrohungsanalyse und Evaluierung. Kein numerischer Trust-Score festgelegt.

Siehe [Bedrohungsmodell](THREAT-MODEL.de.md) und [Governance](../governance/AUTONOMY-MODEL.de.md).

