# Architektur- und Strategieentscheidungen

[English](README.md)

| ID | Entscheidung | Status |
| --- | --- | --- |
| [ADR-0001](ADR-0001-SDM-NAME.de.md) | SDM-Name statt SDS | Angenommen |
| [ADR-0002](ADR-0002-RESEARCH-FIRST.de.md) | Research-first und Wiederverwendungsevaluierung | Arbeitsrichtung; Eigentümerentscheidung offen |
| [ADR-0003](ADR-0003-TWO-STAGE-STRATEGY.de.md) | Zweistufenstrategie und Kapazitätsgrundsatz | Angenommen, präzisiert durch ADR-0004 |
| [ADR-0004](ADR-0004-INCREMENTAL-IMPLEMENTATION.de.md) | Iterative reale Implementierung, menschliche Kontrolle, Anbieterunabhängigkeit | Bestätigte Richtung |

## Entscheidungsformat
Jede ADR erfasst Titel, Datum, Status, Kontext, Grenzen, Alternativen, Vorschlag/Entscheidung, Folgen, Nachweise, Freigabe und Überprüfungsanlass. Status: vorgeschlagen, angenommen, abgelehnt, ersetzt. Abgelehnte/ersetzte Entscheidungen mit Verweisen erhalten; Geschichte nicht stillschweigend umschreiben. Wesentliche Entscheidungen benötigen erfasste Eigentümerfreigabe.

Offen: fokussierter Reuse/Build-Umfang, konkretes Adapterprotokoll, Python-Basis/Paketierung, SQLite-Schema/Backup, Isolation und Projektbenutzerdelegation, Dienst/Host/Ressourcenlimits, konkreter UFC-Auftrag, Anbieterfähigkeiten/Quotas. Python 3 und SQLite gewählt; übrige Beispiele nicht verbindlich. Siehe [DR-Prozess](../strategy/IMPLEMENTATION-BRIEF.de.md#decision-requests-dr).

## Offene Entscheidungsanfragen

| ID | Frage | Status |
| --- | --- | --- |
| [DR-0003](DR-0003-REFERENCE-HOST-CONTAINMENT.de.md) | Referenzhost und mögliche Isolationsgrenze für erste reale Ausführung | Vorgeschlagen; Eigentümerentscheidung und Hostnachweise offen |
