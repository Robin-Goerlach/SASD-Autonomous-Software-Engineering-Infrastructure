# Strategische Roadmap

[English](ROADMAP.md)

Status: vorgeschlagene Meilensteine, keine Release-Termine oder Versionsnummern.

| Phase | Ergebnis | Abschlusskriterium |
| --- | --- | --- |
| 0 Forschung | Charter, Anforderungen, Kandidatenliste, reproduzierbare Evaluierung, Lückenanalyse | Eigentümer genehmigt Wiederverwendungs-/Entwicklungsentscheidung und nächsten Umfang |
| 1 SDM-Grundlage | Minimaler persistenter Lebenszyklus, Mock-Adapter, CLI, unabhängige Ergebnisprüfung | Normal-, Abbruch- und ungültige Übergangstests bestanden |
| 2 Resilienz | Checkpoints, Abgleich, Fehlerklassen, begrenzte Wiederholungen, Isolation und lokale Limits | Absturz-/Neustart- und negative Sicherheitstests bestanden |
| 3 Agentenintegration | Unterstützter realer Adapter und kontingentbewusste Unterbrechungen | Autorisierter Sandbox-Lauf mit dokumentierten Anbieterlimits |
| 4 Verifikation/Governance | Geschützte Kriterien, Nachweise, Freigaben und Audit | Falsche Fertigmeldung abgelehnt, erforderliche Freigabe erzwungen |
| 5 Autonome Workflows | Abhängigkeiten, begrenzte Korrekturen, Agentenübergabe | L3-Delegation unabhängig validiert |
| 6 Erweiterung | Begründete Integrationen, Remote-Worker, Plattformadapter | Bedarf, Bedrohungsmodell und Abnahme etabliert |

Teilschritte Phase 0: 0.1 Dokumentation; 0.2 Charter; 0.3 Prinzipien; 0.4 Stand der Technik; 0.5 Kandidatenprüfung; 0.6 Testprotokoll; 0.7 praktische Evaluierung; 0.8 Lückenanalyse; 0.9 Entscheidung. Planungsnummern, keine Softwareversionen.

GUI, Kubernetes, Hochverfügbarkeit, Windows-/macOS-Implementierungen, selbstmodifizierende Kontrollschicht, unbegrenzte Planung und automatische Releases nicht vor dem ersten nachgewiesenen Workflow priorisieren. Unabhängige Prüfung und Sicherheit beginnen mit der ersten ausführbaren Arbeit, nicht erst in Ausbauphasen. Prioritäten an jedem Entscheidungstor prüfen.
