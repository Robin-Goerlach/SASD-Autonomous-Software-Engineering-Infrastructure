# SDM-Job- und Versuchsmodell

[English](JOB-MODEL.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Unveränderliche Jobspezifikation (konzeptionell)
| Feld | Semantik |
| --- | --- |
| job_id, project_id, spec_revision | Stabile Identität und unveränderliche Spezifikationsversion |
| objective, requirement_refs, exclusions | Autorisierter Umfang und Traceability |
| base_commit, repo_identity, architecture_ref | Exakte Ausgangsbasis |
| criteria_ref, policy_ref, approval_ref | Versionierte Kriterien und Befugnisse |
| depends_on, eligible_capabilities | Voraussetzungen und kompatible Adapter |
| allowed_actions, workspace_policy, data_class | Grenzen und Übertragungsrestriktionen |
| limits | Zeit, lokale Rechen-/Speicher-, Retry- und Kostenlimits |
| expected_artifacts | Kandidat und erforderliche Nachweise |

## Veränderbarer Ausführungsdatensatz
Zustand/Zustandsversion; Versuchs-ID; Adapteridentität/Fähigkeiten; Arbeitsbereich und Workeridentität; Zeitpunkte; Ressourcenbeobachtungen; letzter verifizierter Checkpoint; Fehlerklasse; Artefaktprüfsumme; Prüf- und Freigabeverweise. Jeder Übergang und Versuch bleibt Auditnachweis; Geschichte nicht überschreiben.

Pflichtverweise und Abhängigkeitszyklen validieren; unbekannte Pflichtfähigkeiten ablehnen. Absicht vor Start persistieren. Anforderungs-/Policyänderungen erzeugen neue unveränderliche Revisionen; bestehende Autorisierung neu bewerten. Keine Passwörter, Tokens oder verborgenen Modellgedanken. JSON-/YAML-Schemata erst nach Schnittstellenevaluierung; Felder sind semantische Anforderungen, kein festes Drahtformat.

