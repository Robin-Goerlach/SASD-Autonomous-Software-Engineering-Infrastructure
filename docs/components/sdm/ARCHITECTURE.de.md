# SDM-Architektur

[English](ARCHITECTURE.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Interne Verantwortlichkeiten
Vorgeschlagene logische Module: Jobdienst (Validierung/Versionierung), Zustandsmaschine, Scheduler (Eignung/Parallelität), Prozesssupervisor (Workerlebenszyklus), Adapterregister, Ressourcenpolicy, Checkpoint-/Recovery-Koordinator, Audit-/Nachweisschnittstelle und Management-API. Keine separaten Prozesse vorgeschrieben. Verifier und Autorisierungsinstanz bleiben außerhalb einseitiger SDM-Kontrolle.

## Ausführungsfolge
Spezifikation und Policy validieren; Absicht und Versuchs-ID persistieren; Arbeitsbereich und Ressourcenfreigabe erwerben; Worker über Executor starten; Ereignisse erfassen; Ende und Artefakte abgleichen; unabhängige Prüfung anfordern; Ergebnis und erforderliche Freigabe bearbeiten; dauerhaften Status abschließen. Bei Unklarheit Recovery-Bedarf speichern und vor Wiederholung abgleichen.

## Konsistenz
Transaktionale Zustandsänderungen mit erwarteten Versionen. Eigentum an Versuch serialisieren, Workeridentität von wiederverwendeter OS-PID unterscheiden, bei späteren mehreren Managern Leases/Fencing erfassen. Externe Nebenwirkung lässt sich nicht durch Datenbanktransaktion zurückrollen; Absicht erfassen, Ergebnis beobachten, abgleichen. Keine Exactly-once-Annahme.

Mögliche Implementierungen: lokales modulares Programm, Workflow-Engine-Integration oder Erweiterung vorhandenen Orchestrators. Fokussierte Reuse-Entscheidung treffen. Python 3 und SQLite gewählt; genaue Paketierung, Schema und Executormechanismus offen.


## Erster realer Schnitt
Python-3-Kontrollmodule und SQLite-Zustand. Generische Prozessanfrage/-ergebnis, tatsächliche Prozessidentität und Timeout/Abbruch von Adapterevents trennen. Keine Shell aus untrusted Eingaben; explizites Executable/argv, cwd, Umgebung, Identität, Limits und Logs. Absicht vor Start speichern, tatsächlichen Worker bei Crash abgleichen; Doppelstarts verweigern. Echter Codex ab M01+M02, geschützter unabhängiger Check, kein eigener Mock. Kontrollruntime unabhängig von Projektpfaden. Kein eigener Daemon je Modul. Siehe [Implementierungsbriefing](../../strategy/IMPLEMENTATION-BRIEF.de.md) und [Umgebungsentwurf](../../architecture/DEVELOPMENT-ENVIRONMENTS.de.md).
