# Komponentengrenzen

[English](COMPONENT-BOUNDARIES.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

| Komponente | Zuständig für | Nicht zuständig für |
| --- | --- | --- |
| Planung | Vorschlag autorisierter Arbeitspakete und Abhängigkeitsgraph | Einseitige Umfangs- oder Policy-Änderungen |
| SDM | Jobzustand, Orchestrierung, Ausführung, Recovery, Eskalation | Letzte Abnahme oder ethische Ausnahme |
| Adapter | Agentenprotokoll und Fähigkeitsnormalisierung | Autorisierung oder unbegrenzte Credentials |
| Executor | Arbeitsbereichs-/Prozesslebenszyklus und erzwungene Limits | Jobabnahme oder Policy-Änderung |
| Policy | Zulässigkeitsentscheidungen und Begründung | Ungeprüfte Selbstausweitung |
| Verifier | Geschützte Prüfungen und Nachweisbindung | Kandidatenimplementierung in derselben Vertrauensdomäne |
| Speicher | Dauerhafte Datensätze, Herkunft, Zugriffsschutz | Autonome Entwicklungsentscheidungen |
| PIMS-Schnittstelle | Verweise auf freigegebenes Projektwissen | Vollständige doppelte Projektverwaltung |
| Management | Einsicht und autorisierter Eingriff | Umgehung der Kontrollschicht |

## Grenzreview
Für jede neue API Verantwortlichen, Ein-/Ausgaben, Fehlersemantik, Datenklassifikation und Durchsetzungsort bestimmen. Überschreiten einer Vertrauensgrenze benötigt Autorisierung und Nachweis. Zunächst direkte modulare Schnittstellen bevorzugen; Remote-Protokolle bei tatsächlichem Bedarf. Ändert Wiederverwendung Zuständigkeiten, Zuordnung erfassen und Grenzen testen statt identische interne Komponenten zu erzwingen.


## Ergänzende Grenzregeln
Generischer Executor: Prozessstart/-beobachtung/-stopp, Umgebung, Identität und externe Limits; keine Anbieter-Quota-Deutung. Adapter: unterstützte Anbieterereignisse, opake Sitzung, Verbrauch/Authintegration; kein Scheduler-/Policybesitz. Provisioning: System-/Paket-/Toolchain-Einrichtung und Besitzinventar; keine Jobausführung. Lebenszyklusadministration: konsistente Sicherung/Import/Entfernung, Dispatch-Fencing; keine Projektdatenlöschung. Remote-/CI-Verifikation: Zielidentität und exakte Kandidatenergebnisse; keine Releaseautorität. Siehe [Agentenvertrag](../components/sdm/AGENT-INTERFACE.de.md), [Umgebung](DEVELOPMENT-ENVIRONMENTS.de.md) und [Lebenszyklus](../operations/INSTALLATION-LIFECYCLE.de.md).
