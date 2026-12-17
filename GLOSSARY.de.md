# Glossar

[English](GLOSSARY.md)

| Begriff | Bedeutung in ASEI |
| --- | --- |
| ASEI | SASD Autonomous Software Engineering Infrastructure, Gesamtsystem |
| SDM | SASD Development Manager, bestätigter operativer Komponentenname |
| SDS | SASD Development Standard; historisch Development Supervisor in frühen ASEI-Gesprächen |
| RDS | SASD Rapid Development Standard |
| Job | Versionierte autorisierte Einheit Entwicklungsarbeit |
| Attempt | Ein identifizierter Ausführungsversuch eines Jobs, nicht der Job selbst |
| Agent | Menschlicher oder automatisierter Akteur zur Erzeugung oder Prüfung von Arbeit |
| Adapter | Fähigkeitsbezogene Übersetzung zu unterstützter Agentenschnittstelle |
| Checkpoint | Identifiziertes Artefakt plus dauerhafter Zustand, Herkunft und Recovery-Kontext |
| Recovery | Zustandsabgleich mit autorisierter Fortsetzung, Wiederholung oder Eskalation |
| Quota | Anbieter- oder lokale Nutzungsgrenze; nicht gleich Rate Limit oder Kostenbudget |
| Rate Limit | Nutzungsgrenze pro Zeitfenster |
| Budget | Autorisierte Ausgaben- oder Ressourcenmenge |
| Evidence | Zuordenbare Beobachtung zu Artefakt, Kriterien und Umgebung |
| Verifikation | Prüfung anhand definierter Kriterien, unabhängig von Ergebniserzeugung |
| Abnahme | Autorisierte Entscheidung über erfüllte Kriterien und Freigaben |
| Negative Trust | Begrenztes, erworbenes, neu bewertetes und widerrufbares Vertrauen |
| Control Plane | Geschützte Orchestrierungs-, Policy- und Zustandsfunktionen |
| Worktree | Separate Git-Arbeitskopie, keine Sandbox |
| Sandbox | Durchgesetzte Ausführungsgrenze; Wirksamkeit abhängig vom Bedrohungsmodell |
| Idempotenz | Wiederholung mit beabsichtigter Wirkung höchstens einer erfolgreichen Anwendung |
| Reconciliation | Abgleich aufgezeichneter und beobachteter Zustände einschließlich externer Nebenwirkungen |
| L2 | Überwachte Ausführung; erstes praktisches Autonomieziel |
| Phase 0 | Forschung und Evaluierung vor der Build-versus-Reuse-Entscheidung |
| Stufe 1 | Praktisch nutzbarer Linux-SDM mit echtem Codex; Test-Doubles nur als Fixtures, echter Codex zuerst |
| Stufe 2 | Erfahrungsbasierter Ausbau |

## Weitere Begriffe
- Decision Request (DR): blockierender/nichtblockierender menschlicher Entscheidungsvorschlag; wesentliche angenommene Entscheidungen werden ADRs.
- Erste nutzbare Iteration: reale begrenzte Betriebsfunktion, nicht vollständige Stufe 1.
- Anbieteradapter: austauschbare fähigkeitsbezogene Protokollimplementierung; keine Policy-Autorität.
- Uninstall: eigene Runtime entfernen, Daten erhalten. Purge: separat autorisierte Löschung eigener Daten.
- Kontrolllaufzeit: explizites ASEI-Python unabhängig von Projektumgebung.
