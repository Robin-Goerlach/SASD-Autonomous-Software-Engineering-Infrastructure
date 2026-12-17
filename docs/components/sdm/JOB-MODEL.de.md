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


## Umgebungs- und Anbieterherkunft
Effektives Projektkonto/UID-Zuordnung, Runtime-/Werkzeugpfade/exakt aufgelöste Versionen, Umgebungsfingerprint (keine Secrets), Host-/Zielidentität, Adapter-/Protokoll-/Executableversion und Fähigkeiten je Versuch speichern. Anbietersitzungsref opak getrennt vom portablen Job; Anbieter-/Kontoumfang und Verbrauchsquelle. Bei Anbieterwechsel neuer Versuch nach autorisierter Datenpolicy/kompatiblem Checkpoint. Wesentliche Umgebungsänderung braucht genehmigte neue Basis; Freigabe nicht still wiederverwenden. Remote-/CI-Nachweise erfassen Ziel, Kandidatendigest, Kriterien und Runidentität. Decision-Request-Refs/Blockade persistent. Migration erhält IDs, ordnet lokale Pfade neu zu, kein Dispatch beim Import.
