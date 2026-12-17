# Vergleichsprojekte — ausführliche Forschungsnotizen

[English](COMPARABLE-REPOSITORIES.md)

> Dokumentationssichtung am 16.12.2026 (E1). Öffentliche Repository-/Dokumentationsseiten wurden erneut gefunden; konkrete Commitstände, Lizenzen und Implementierungsverhalten sind vor Übernahme zu fixieren und zu prüfen. Keine Installation, kein Codeaudit, keine praktischen Tests. Ideen und Prioritäten sind ASEI-Ableitungen, keine Aussagen über nachgewiesene Eignung.

## Zweck und Auswahl

Dieses Dossier ergänzt die [Kandidatenübersicht](STATE-OF-THE-ART.de.md). Es beschreibt alle dort genannten 16 Untersuchungspositionen (Gas Town und Gas City getrennt, insgesamt 17 Repositories). Die erste Stufe verlangt einen kleinen lokal nutzbaren Codex-Manager, nicht die Nachbildung einer großen Plattform. Vergleiche zunächst C01, C03, C02 und C16; C04 und C10 bei verbleibenden Lücken. Die übrigen Kandidaten sind gezielte Referenzen oder spätere Ausbauoptionen.

## C01 — OpenAI Symphony

**Repository:** https://github.com/openai/symphony

**Weitere Quelle:** https://github.com/openai/symphony/blob/main/SPEC.md

**Dokumentierte Ausrichtung (E1):** Spezifikationsgetriebener Issue-Orchestrator mit Elixir-Referenzimplementierung. Trackeradapter normalisiert Aufgaben, Scheduler wählt geeignete Jobs, Workspace-Manager trennt Arbeitskopien, Codex-App-Server-Runner streamt Status. Repository-eigene WORKFLOW.md trennt Einstellungen und Prompt; Dispatch-Validierung sowie Retry/Abgleich sind spezifiziert.

**Mögliche Ideen für ASEI (Hypothese):** Spezifikation vor eigenem Scheduler studieren: typisierte Konfiguration, Issue-Identität, Workspace-Lebenszyklus, strukturierte Ereignisse und Timeout-Unterscheidung. Lokale Jobquelle erproben statt Tracker für ASEI vorauszusetzen.

**Offene Prüfungen:** Überlebt dauerhafter Zustand einen Host-Neustart unabhängig von Tracker/Workspace? Welches unterstützte Quota-Signal existiert? Lassen sich unabhängige Abnahme und lokale Limits ohne große Erweiterungen erzwingen?

**Priorität:** Hoch / zuerst untersuchen.

## C02 — AgentFlow (robse7en)

**Repository:** https://github.com/robse7en/AgentFlow

**Weitere Quelle:** https://github.com/robse7en/AgentFlow/blob/main/docs/installation.md

**Dokumentierte Ausrichtung (E1):** Deterministische Orchestrierung für Anforderungsfreigabe, Implementierung und Review mit Claude Code, Codex und Copilot. Separate Git-Worktrees und geführtes Setup mit Python, Node.js, Git und Zellij. UI und Terminalmultiplexing ergänzen Funktionen über einen minimalen Dienst hinaus.

**Mögliche Ideen für ASEI (Hypothese):** Trennung von Workflowcontroller und Agent, checkpointgebundenes Review, explizite Anforderungsfreigabe und begrenzte Nacharbeit übernehmen. Vor Gesamtübernahme einen minimalen Headless-Pfad prüfen.

**Offene Prüfungen:** Kann echter Codex-Job nach Manager-/Hostausfall fortgesetzt werden? Sind Kriterien vor Agenten geschützt? Unterscheidet Quota Abonnement/API-Budget? Aufwand messen und Sitzungspersistenz prüfen.

**Priorität:** Hoch / zuerst untersuchen.

## C03 — Issue-Orchestrator

**Repository:** https://github.com/issue-orchestrator/issue-orchestrator

**Weitere Quelle:** https://github.com/issue-orchestrator/issue-orchestrator/blob/main/README.md

**Dokumentierte Ausrichtung (E1):** GitHub-Issue-zentrierte Kontrollschicht: geeignete Issues zu Agentenanbietern, Worktrees je Issue, Validierung, Review, begrenzte Nacharbeit und menschliche Merge-Freigaben vor Veröffentlichung. Eigene Erfolgsmeldungen gelten als nicht vertrauenswürdig; tatsächlicher Commit wird geprüft. Labels und beobachteter Workspace bilden externe Recovery-Wahrheit.

**Mögliche Ideen für ASEI (Hypothese):** Starke Referenz für unabhängigen Abschluss und Abgleich. Gates auf SYS-06/S1-14 abbilden, Artefaktbindung untersuchen; lokales Jobbackend erwägen, falls GitHub-Abhängigkeit unerwünscht. Qualitätsvertrag studieren statt neuen Reviewprozess erfinden.

**Offene Prüfungen:** Unterstützt es Codex-Abonnementquota, Sitzungsneustart und lokale Queue? Gibt es echte Isolation zusätzlich zu Worktrees? Tracker-/Netzfehler ohne Verlust autorisierter Arbeit testen.

**Priorität:** Hoch / zuerst untersuchen.

## C04 — Agentic SOP

**Repository:** https://github.com/imhttran/agentic-sop

**Weitere Quelle:** https://github.com/imhttran/agentic-sop/blob/main/docs/guides/PROJECT-SETUP.md

**Dokumentierte Ausrichtung (E1):** SDLC-orientierte Go-Plattform mit Modellrouting, Plan und Taskgraph aus einem PRD, Implementierung, Prüfung und menschlicher Freigabe. Setup-Leitfaden zeigt Initialisierung und Planung getrennt oder als kombinierten Lauf; Workflow umfassender als Stufe 1.

**Mögliche Ideen für ASEI (Hypothese):** Explizite Phasengrenzen, Workflowzustand und Abnahmegates studieren. Persistenzschema und Ausführung eines einzelnen begrenzten Jobs ohne gesamten SDLC prüfen; schmalen Baustein nur bei passendem Vertrag übernehmen.

**Offene Prüfungen:** SQLite-/Zustandsannahmen an fixierter Revision, Absturzkonsistenz, aktuelle Codex-Fähigkeiten, Modellkosten und Isolation prüfen. Dokumentationsumfang oder Commitzahl nicht mit Zuverlässigkeit gleichsetzen.

**Priorität:** Hoch / zweite fokussierte Untersuchung.

## C05 — Tencent LoopForge

**Repository:** https://github.com/Tencent/LoopForge

**Weitere Quelle:** https://github.com/Tencent/LoopForge/blob/main/docs/deployment.md

**Dokumentierte Ausrichtung (E1):** Selbstgehostete Softwarelieferplattform mit Agentenschritten, Skripten, Reviewerrollen, Docker-Sandboxes, menschlicher Freigabe und wiederverwendbaren LOOP-Workflows. Dokumentation zeigt breitere Teamplattform und GitHub-Lieferweg; Zugriffs- und Deploymentannahmen prüfen.

**Mögliche Ideen für ASEI (Hypothese):** Nützliches Stufe-2-Muster für deterministische Werkzeuge plus Agenten, Workflowvorlagen, feste Reviewer und Nachweise. Stufe 1 könnte engen Executor oder Testkonvention übernehmen, nicht zwingend ganze Plattform.

**Offene Prüfungen:** Instanzweite Datensicht, Netzbindung, Sandboxannahmen, Abhängigkeiten und RAM prüfen; Checkpoint-Recovery und Codex-Quotas verifizieren. Nicht auf Produktion installieren oder öffentlich exponieren.

**Priorität:** Mittel / Stufe-2-Referenz.

## C06 — Genentech Pinard

**Repository:** https://github.com/Genentech/pinard

**Weitere Quelle:** https://github.com/Genentech/pinard

**Dokumentierte Ausrichtung (E1):** Go-orientierte Conductor-/Worker-Orchestrierung mit dauerhaften Nachrichten und persistentem Gedächtnis für geprüfte Änderungen aus GitLab-/GitHub-Issues. Dokumentation beschreibt Kontrollhost-CLI/Dienst, Workerrollen, NATS-bezogene Bereitstellung und Container; Quellinstallation hat mehrere Laufzeitabhängigkeiten.

**Mögliche Ideen für ASEI (Hypothese):** Dauerhafte Ereignisjournale, Workeridentität, Bestätigung und Recovery-Semantik studieren; mit kleinem SQLite-Journal vergleichen. Zustandspersistenz von Notwendigkeit verteilter Broker trennen.

**Offene Prüfungen:** Was geschieht mit unbestätigten oder teilausgeführten Schritten nach Hostausfall? Werden Nebenwirkungen abgeglichen statt blind wiederholt? Lässt sich Architektur für einen Host reduzieren? Quota und Freigabe genau prüfen.

**Priorität:** Mittel / gezielte Recovery-Studie.

## C07 — autoswe

**Repository:** https://github.com/autonomus-swe/autoswe

**Weitere Quelle:** https://github.com/autonomus-swe/autoswe

**Dokumentierte Ausrichtung (E1):** Autonomer Agent mit API-/Worker-Trennung, PostgreSQL/Redis, OpenAI-kompatiblen Endpunkten und Docker-Ausführung. README beschreibt Nicht-root-Container, entfernte Capabilities, schreibgeschützten Root, CPU-/RAM-/Prozesslimits, enge Mounts und eingeschränktes Netz; Git-Aktionen als Hostwerkzeuge.

**Mögliche Ideen für ASEI (Hypothese):** Expliziten Sandboxvertrag, Credentialtrennung, typisierte Werkzeuge, Geheimnisredaktion und Integrationstests studieren. Kandidatenmuster für SDM-Isolation statt Grund, Codex zu ersetzen.

**Offene Prüfungen:** Dokumentierte Isolation an synthetischen Schutzgütern, Speicher/Recovery und Kosten unabhängig testen. Prüfen, ob Codex CLI mit unterstützter Anmeldung in Grenze passt; nicht als bereits unterstützt behaupten.

**Priorität:** Mittel / Isolationsreferenz.

## C08 — OpenHands

**Repository:** https://github.com/OpenHands/OpenHands

**Weitere Quelle:** https://github.com/OpenHands/OpenHands/blob/main/README.md

**Dokumentierte Ausrichtung (E1):** Agent Canvas dient als Kontrollzentrum mit lokalen, entfernten oder Cloud-Backends. README nennt OpenHands, Codex, Claude Code, Gemini und weitere kompatible Agenten. Separate SDK-/Runtime-Repositories sind mögliche Integrationsflächen.

**Mögliche Ideen für ASEI (Hypothese):** Fähigkeitserkennung und Backendabstraktion studieren; software-agent-sdk und Ausführungsverträge prüfen. Vorhandene Schnittstelle kann später Aufwand für heterogene Agenten und Remote-Worker sparen.

**Offene Prüfungen:** Welche Komponente besitzt dauerhaften Jobzustand und tatsächliche Sandboxpolicy? Läuft echter Codex mit Abonnementquota und kontrollierter Recovery? Lizenzen und Minimaldeployment je Repo separat prüfen.

**Priorität:** Mittel / Integration und Stufe 2.

## C09 — Paperclip

**Repository:** https://github.com/paperclipai/paperclip

**Weitere Quelle:** https://github.com/paperclipai/paperclip/blob/master/docs/guides/board-operator/managing-agents.md

**Dokumentierte Ausrichtung (E1):** Agentenmanagementplattform mit organisatorischen Aufgaben, periodischen Heartbeats, Rollen und Budgets. Aktuelle Agentenverwaltungsdokumentation unterscheidet ausdrücklich Geldbudgets von als null Dollar erfasster Abonnementnutzung. Relevant für Trennung von Kosten und Quota.

**Mögliche Ideen für ASEI (Hypothese):** Jobaktivierung, Budgetreservierung, Leerlauf und rollenbasierte Freigaben studieren; explizite Verbrauchsklassifikation statt ganzer simulierter Firmenhierarchie übernehmen. Nützlich für Governance Stufe 2.

**Offene Prüfungen:** Erschöpftes Abonnement unabhängig vom Geldbudget, verzögerten Verbrauch, fehlende Budgetpolicy und parallele Aktivierungen testen. Unabhängige Softwareabnahme ist separate, durch Budgetverwaltung nicht belegte Anforderung.

**Priorität:** Mittel / Budgetreferenz.

## C10 — Agent Orchestrator

**Repository:** https://github.com/OrchestratorInc/agent-orchestrator

**Weitere Quelle:** https://github.com/OrchestratorInc/agent-orchestrator/blob/main/AGENTS.md

**Dokumentierte Ausrichtung (E1):** Multi-Agenten-Lieferplattform für Aufgaben, Sitzungen und Pull Requests mit Desktop-/Mobiloberflächen. Repositoryanweisungen beschreiben Go-Backend mit CLI, Loopback-Dienst, SQLite, Lifecycle/Reaper und Runtime-/Workspace-/Agent-/Tracker-Adaptern. Aktuelles Backend unterscheidet sich von älteren Versionen; fixierte Revision studieren.

**Mögliche Ideen für ASEI (Hypothese):** Besonders relevante Dienst-/CLI-Trennung und Worker-Reaping; minimales Headless-Backend mit Stufe 1 vergleichen. Adaptergrenzen und Diagnosekonzepte bei nachgewiesener Passung nutzen.

**Offene Prüfungen:** Kann Auto-Merge deaktiviert und unabhängige Prüfung erzwungen werden? Was überlebt Hostneustart, wie werden verwaiste Prozesse behandelt, welche Codex-Quota-Signale unterstützt? Lizenz prüfen, keine Übernahme anhand Sterne.

**Priorität:** Hoch / Reservekandidat Stufe 1.

## C11a — Gas Town

**Repository:** https://github.com/gastownhall/gastown

**Weitere Quelle:** https://github.com/gastownhall/gastown

**Dokumentierte Ausrichtung (E1):** Multi-Agenten-Workspace-Manager mit persistenten Aufgaben-/Worktree-Konzepten, rollenorientierter Koordination und Telemetrie. README beschreibt Git-gestützte Hooks und Arbeit über Agentenneustarts hinweg sowie Convoy-/Aufgabenkoordination und Betriebsereignisse.

**Mögliche Ideen für ASEI (Hypothese):** Trennung von Aufgabendatensatz und Sitzung, wiederverwendbare Workflows und strukturierte Lebenszyklustelemetrie studieren. Rollenkomplexität nicht für Ein-Agent-Stufe 1 übernehmen.

**Offene Prüfungen:** Zustandskonsistenz über Hostneustart, geschützte Kriterien, Ressourcenlimits, Credentials und Abhängigkeiten prüfen. Worktree-Persistenz beweist keine Sandbox oder vollständige Recovery.

**Priorität:** Später / Multi-Agenten.

## C11b — Gas City

**Repository:** https://github.com/gastownhall/gascity

**Weitere Quelle:** https://github.com/gastownhall/gascity

**Dokumentierte Ausrichtung (E1):** Orchestration-Builder-SDK mit Formeln als Graphen, Arbeit im versionierten Speicher, Verteilung bereiter Aufgaben und Abhängigkeits-/Reviewgates. README beschreibt zeit-/ereignisgesteuerte Orders, wiederverwendbare Packs, mehrere Runtimes und Agenten.

**Mögliche Ideen für ASEI (Hypothese):** Nützliche Stufe-2-Referenz für wiederverwendbare Workflowgraphen, Abhängigkeiten und Agenten-/Runtimeportabilität. Dateibasierte gegen umfangreichere Taskspeicher vergleichen; keine DAG-Engine in Stufe 1 verlangen.

**Offene Prüfungen:** Ressourcenbedarf, Absturzsemantik und separaten Verifier-Schutz prüfen. Verhältnismäßigkeit von Abhängigkeiten und Runtime für Zielaufgaben bestimmen.

**Priorität:** Später / Workflowausbau.

## C12 — Multi-Agent Orchestrator (kevinkicho)

**Repository:** https://github.com/kevinkicho/multi-agent-orchestrator

**Weitere Quelle:** https://github.com/kevinkicho/multi-agent-orchestrator

**Dokumentierte Ausrichtung (E1):** Koordiniert OpenCode-Worker mit LLM-basierter Planungs-/Supervisor-Schicht. Dokumentation zeigt konfigurierbare Stall-, Neustart- und Zykluslimits, Anbieterconfig, Dashboard und begrenzten Worker-GitHub-Zugriff. Modellbasierte Steuerung unterscheidet sich von ASEIs deterministischem Ansatz.

**Mögliche Ideen für ASEI (Hypothese):** Begrenzte Neustartzähler, Liveness, Credentialbegrenzung und explizite Konfiguration studieren. Kritische Policy-/Zustandsübergänge deterministisch halten; kein zweites LLM zwingend zur Überwachung des ersten.

**Offene Prüfungen:** Kosten der Supervisor-Inferenz, Absturzpersistenz, Codex-Kompatibilität, menschliche Freigabe und tatsächliche Prüfunabhängigkeit prüfen. Wiederverwendbarkeit deterministischer Teilmenge testen.

**Priorität:** Später / Überwachungsideen.

## C13 — Temporal

**Repository:** https://github.com/temporalio/temporal

**Weitere Quelle:** https://github.com/temporalio/documentation/blob/main/docs/evaluate/understanding-temporal.mdx

**Dokumentierte Ausrichtung (E1):** Allgemeine dauerhafte Workflowplattform, die persistente Ereignishistorie zur Rekonstruktion von Ausführung nutzt. Workflowsemantik, kein spezifischer Coding-Agent-Manager. Determinismus, Activity-Retry und Nebenwirkungsgrenzen korrekt entwerfen.

**Mögliche Ideen für ASEI (Hypothese):** Replay der Ereignishistorie, Timer, Retry-Policies, Idempotenz und Abgleich studieren. Übernahme erwägen, falls komplexes Scheduling lokale Queue übersteigt; Konzepte auch ohne Temporal-Abhängigkeit nutzen.

**Offene Prüfungen:** Server-/Speicher-/Workerbedarf auf Zielhost messen. Prozessnebenwirkungen und Abbruchsemantik prüfen; dauerhafter Workflowzustand garantiert keine Exactly-once-Nebenwirkung.

**Priorität:** Mittel / Baustein dauerhafte Ausführung.

## C14 — LangGraph

**Repository:** https://github.com/langchain-ai/langgraph

**Weitere Quelle:** https://github.com/langchain-ai/langgraph/blob/main/libs/checkpoint/README.md

**Dokumentierte Ausrichtung (E1):** Graphbasiertes Agentenworkflow-Framework mit Checkpointern für Graphzustand, Unterbrechung und Human-in-the-loop. Checkpoints wirken an Graph-Ausführungsgrenzen; nicht automatisch Persistenz beliebiger Subprozesse.

**Mögliche Ideen für ASEI (Hypothese):** Graphcheckpoints, Unterbrechungs-/Freigabemodell und Zustandsserialisierung für Stufe 2 studieren. Für Stufe 1 zuerst einfache Zustandsmaschine vergleichen.

**Offene Prüfungen:** Konsistenz externer Git-/Prozesseffekte, Speicherdauerhaftigkeit, Sicherheitsgrenzen und Abhängigkeiten prüfen. Mehrwert ohne internen LLM-Workflow?

**Priorität:** Später / Workflowbaustein.

## C15 — SWE-ReX

**Repository:** https://github.com/SWE-agent/SWE-ReX

**Weitere Quelle:** https://github.com/SWE-agent/SWE-ReX

**Dokumentierte Ausrichtung (E1):** Runtime-Schnittstelle zur Befehlsausführung in lokalen oder Cloud-Sandboxumgebungen; wiederverwendbare Ausführungsschicht, keine vollständige Entwicklungs-/Governanceplattform.

**Mögliche Ideen für ASEI (Hypothese):** Executor-API, Lebenszyklus und Portabilität studieren; prüfen, ob eigener Isolationsaufwand sinkt. SDM-Autorisierung, Queue und Verifikation vom Backend unabhängig halten.

**Offene Prüfungen:** Genaues Backend-Bedrohungsmodell, lokalen Support, Credentials/Netzpolicy, Timeout/Abbruch und echte Codex-Kompatibilität prüfen. Runtimeabstraktion beweist keine Isolation.

**Priorität:** Mittel / Ausführungsbaustein.

## C16 — OpenAI Codex

**Repository:** https://github.com/openai/codex

**Weitere Quelle:** https://developers.openai.com/codex/noninteractive/

**Dokumentierte Ausrichtung (E1):** Terminal-Coding-Agent. Offizielle nichtinteraktive Doku beschreibt codex exec für Skripte/CI; App-Server-Doku strukturierte Integration für Authentifizierung, Verlauf, Freigaben und Ereignisse und empfiehlt SDK für Jobautomatisierung. Codex ist Ausführungsziel statt konkurrierender Gesamtinfrastruktur.

**Mögliche Ideen für ASEI (Hypothese):** Strukturierte exec-Ausgabe und unterstütztes Resume, SDK und App-Server an installierter Version vergleichen. Kleinste unterstützte S1-taugliche Schnittstelle wählen; explizite Sandbox-/Freigabeeinstellungen, Ereignisse ohne TUI-Parsing.

**Offene Prüfungen:** Tatsächlich unterstützte Abonnementquota-/Reset-Signale, Sitzungsreferenzen und Recovery testen; unbekannt von nicht verfügbar unterscheiden. Keine Umgehung oder stiller kostenpflichtiger API-Fallback. App-Server: https://developers.openai.com/codex/app-server/

**Priorität:** Zwingend / sofort.

## Übernahmeentscheidung und nächste Schritte

Je Kandidat zuerst Lizenz, Commit, Betriebsmodell und unterstützte Schnittstellen erfassen. Danach denselben kleinen Git-Testjob und die für Stufe 1 kritischen Szenarien ausführen: persistente Queue, realer Codex, Quota, kontrollierter Neustart, keine Doppelausführung, externe Isolation, unabhängiger Test, Bericht und menschliche Freigabe. Fehlende Nachweise bleiben unbekannt. Ideen sind keine Codeübernahme; vor Übernahme von Code Lizenz- und Herkunftspflichten klären. Nur wenn eine Lücke relevant und die Lösung verhältnismäßig ist, selbst entwickeln.

Siehe [Lastenheft Stufe 1](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md), [Testkatalog](../evaluation/TEST-CATALOG.de.md) und [Lückenanalyse](GAP-ANALYSIS.de.md).

## Aktualisierter Untersuchungsumfang (17.12.2026)
Profile bleiben dokumentationsbasierte Hinweise, keine neuen Kandidatennachweise behauptet. Für Erstauftrag nur einschlägige unmittelbare Reuse-Möglichkeiten und Codex-Schnittstelle prüfen; übrige Szenarien später. Python 3/SQLite gewählt, generischer Executor und echter Codex ab erstem Vertikalschnitt. Anbieterneutrale Grenzen Pflicht; Claude Code späterer realer Prüfkandidat, kein bereits evaluierter Ersatz. UFC-Pilot vor vollständiger Stufe 1; fake-time remote später. Siehe [Implementierungsbriefing](../strategy/IMPLEMENTATION-BRIEF.de.md).
