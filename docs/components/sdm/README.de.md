# SASD Development Manager (SDM)

[English](README.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

SDM ist die operative Koordinationskomponente von ASEI. Er verwaltet autorisierte Entwicklungsaufträge; er ist weder Projekteigentümer noch unbegrenzter Planer oder unabhängige Abnahmeinstanz. Implementierung hängt von Phase 0 ab.

## Aufgaben
Jobannahme und dauerhafter Zustand, Scheduling/Abhängigkeiten, Adapterauswahl, Prozessüberwachung, Quota-/Budget-/Ressourcenlimits, Checkpoints, Recovery, begrenzte Wiederholungen, Eskalation, Artefaktsammlung und Prüfkoordination. Mock-Adapter als erste geplante experimentelle Integration.

## Spezifikationen
- [Anforderungen](REQUIREMENTS.de.md): Funktionsverantwortung und Traceability.
- [Architektur](ARCHITECTURE.de.md): Kontroll-/Datengrenzen.
- [Zustandsmaschine](STATE-MACHINE.de.md): legale Übergänge und Recovery.
- [Jobmodell](JOB-MODEL.de.md): unveränderliche Spezifikation und veränderbarer Ausführungsdatensatz.
- [Agentenschnittstelle](AGENT-INTERFACE.de.md): Fähigkeiten und strukturierte Ergebnisse.
- [Checkpoint und Recovery](CHECKPOINT-RECOVERY.de.md): portable Manifeste und Abgleich.
- [Ressourcenverwaltung](RESOURCE-MANAGEMENT.de.md): getrennte Quota-, Rate- und Budgetregeln.

Keine CLI oder laufender Dienst vorhanden. SDM ist bestätigt gemäß [ADR-0001](../../decisions/ADR-0001-SDM-NAME.de.md).


## Umfang Stufe 1
Echter Codex ist erster erforderlicher Agent. Mock ist nur Testmeilenstein. Ein lokaler Linux-Host und sequenzielle Jobs; siehe [Lastenheft Stufe 1](../../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md). Komponentendokumente umfassen langfristigen Entwurf; keine Stufe-2-Funktionen vor Praxispilot implementieren.
