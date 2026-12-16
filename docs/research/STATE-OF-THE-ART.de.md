# Stand der Technik und Kandidatenübersicht

[English](STATE-OF-THE-ART.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Forschungsfrage
Kann vorhandene Software ASEI-Anforderungen an persistente, ressourcenbewusste, kontrolliert autonome Entwicklung erfüllen oder ist eine neue SDM-Implementierung gerechtfertigt? Direkte Orchestratoren und allgemeine Workflow-, Isolations- und Prüfbausteine untersuchen. Funktionslisten nicht mit nachgewiesenem Verhalten gleichsetzen.

## Erste Untersuchungskandidaten
URLs und Untersuchungsfragen stammen aus der Strategiediskussion. Dies ist **kein erneutes Audit**; Revisionen, Lizenzen, Existenz und Fähigkeiten vor Bewertung prüfen. Nicht verfügbare oder umbenannte Projekte erfassen, statt ihren Status zu erraten.

| ID | Kandidat | Untersuchungsschwerpunkt |
| --- | --- | --- |
| C01 | [OpenAI Symphony](https://github.com/openai/symphony) | Issue-Scheduling, Arbeitsbereiche, Neustartrekonstruktion, Codex; SPEC.md mit Code vergleichen. |
| C02 | [AgentFlow](https://github.com/robse7en/AgentFlow) | Deterministische Governance, checkpointgebundene Reviews, Fortsetzung und Budgets. |
| C03 | [Issue-Orchestrator](https://github.com/issue-orchestrator/issue-orchestrator) | Issue-Zustandsmaschine, unabhängiger Abschlussnachweis, Absturz-Recovery. |
| C04 | [Agentic SOP](https://github.com/imhttran/agentic-sop) | Lokaler Zustand, deterministisches Scheduling und Quality Gates. |
| C05 | [LoopForge](https://github.com/Tencent/LoopForge) | Workflow-Komposition, Freigaben, Isolation und mehrere Agenten. |
| C06 | [Pinard](https://github.com/Genentech/pinard) | Dauerhaftes Journal, verteilte Ausführung und Neustartsemantik. |
| C07 | [autoswe](https://github.com/autonomus-swe/autoswe) | Isolation, Limits und persistenter Agentenzustand. |
| C08 | [OpenHands](https://github.com/OpenHands/OpenHands) | Agenten-SDK, Umgebungen und Orchestrierung. |
| C09 | [Paperclip](https://github.com/paperclipai/paperclip) | Budgets, organisatorische Governance und Auftragskontinuität. |
| C10 | [Agent Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) | Parallele Arbeitsbereiche, Pull Requests, CI und Review-Schleifen. |
| C11 | [Gas Town](https://github.com/gastownhall/gastown) / [Gas City](https://github.com/gastownhall/gascity) | Multi-Agententeams, persistente Jobs und Workflowgraphen. |
| C12 | [Multi-Agent Orchestrator](https://github.com/kevinkicho/multi-agent-orchestrator) | Supervisor, Quota-Koordination und Checkpoints. |
| C13 | [Temporal](https://github.com/temporalio/temporal) | Dauerhafte Workflows und Nebenwirkungsabgleich. |
| C14 | [LangGraph](https://github.com/langchain-ai/langgraph) | Zustandsgraphen, Persistenz und Unterbrechungen. |
| C15 | [SWE-ReX](https://github.com/SWE-agent/SWE-ReX) | Ausführungsumgebungen und Isolationsannahmen. |
| C16 | [Codex](https://github.com/openai/codex) | Unterstützte strukturierte CLI-/SDK-/App-Server-Integration und Usage-Signale. |

Priorität: C03, C02, C01, C04, C05; C06 gezielt für Recovery. C13–C16 sind mögliche technische Bausteine, nicht zwingend vergleichbare Gesamtplattformen.

## Nachweisprozess
Je Kandidat kanonische URL, Prüfdatum, Commit/Tag, Lizenzpflichten, Architektur, Abhängigkeiten, Laufzeit, bekannte Grenzen, Quellenanker und Testergebnisse erfassen. Dokumentationsbehauptungen, Codebefunde und reproduzierte Ergebnisse unterscheiden. Gleiche Anforderungen und Szenarien vergleichen; Versionsänderungen beachten. Sterne sind kein Reifegradnachweis, fehlende Dokumentation kein Beweis fehlender Funktion.

Siehe [Methodik](../evaluation/EVALUATION-METHODOLOGY.de.md), [Lückenanalyse](GAP-ANALYSIS.de.md) und [Entscheidungsregister](../decisions/README.de.md).


## Einzeldarstellungen und Fokus Stufe 1
Siehe [Vergleichsprojekte](COMPARABLE-REPOSITORIES.de.md). C01, C03, C02 und C16 für erste begrenzte Entscheidung priorisieren, C04/C10 bei Bedarf; übrige Kandidaten gezielt oder in Stufe 2 untersuchen. Bis revisionsgebundener Quellprüfung und Tests E1 oder unbestätigt.
