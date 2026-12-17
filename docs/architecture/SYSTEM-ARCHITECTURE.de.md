# Systemarchitektur

[English](SYSTEM-ARCHITECTURE.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Logische Grenzen
Die Kontrollschicht enthält SDM, Policy-Auswertung, Scheduler und geschützten Job-/Nachweiszugriff. Die Ausführungsschicht umfasst begrenzte Entwicklungsarbeitsbereiche und Adapter. Verifikation ist eine getrennte Vertrauensdomäne mit geschützten Kriterien und lesendem Zugriff auf den exakten Kandidaten (Builds in Wegwerfumgebungen). Menschliches Management und Projektinformationssysteme sind externe Akteure mit begrenzten Schnittstellen.

```mermaid
flowchart LR
  H[Menschliche Autorität] --> P[Policy]
  R[Anforderungen] --> M[SDM]
  P --> M
  M --> A[Agentenadapter]
  A --> X[Isolierte Ausführung]
  X --> C[Kandidatenartefakt]
  C --> V[Unabhängige Verifikation]
  M --> S[Zustand und Nachweise]
  V --> S
  V --> H
```

## Verträge
- Planung liefert unveränderliche Jobspezifikationen; Änderungen erzeugen neue Revisionen.
- SDM fordert Ausführung mit Versuchs-ID und Freigabereferenz an; Ausführung liefert Beobachtungen, keine Abnahme.
- Verifier erhält Kandidatenprüfsumme, Kriterienrevision und Umgebungsdefinition; liefert strukturierte signierte oder zuordenbare Nachweise.
- Zustandsspeicher unterstützt atomare Übergänge, Versionsprüfung, eindeutige Versuche und integritätsgeschützte Datensätze.
- Policy-Entscheidungen benennen Aktion, Subjekt, Ressource, Version, Ablauf und Grund. Durchsetzung außerhalb des Agenten.
- Management bietet Status und begrenzte Eingriffe, keinen unbegrenzten Shell-Zugriff.

## Bereitstellungsalternativen
Lokalen modularen Monolithen, Wiederverwendung einer Workflow Engine und Integration eines Orchestrators evaluieren. Recovery-Garantien, Isolation, Bedienaufwand, Portabilität und Lizenzen vergleichen. Kein separater Dienst pro logischer Komponente erforderlich. Lokale Linux-Evaluierung zuerst, keine Produktion.

## Fehlergrenzen
Absturz von Worker, SDM oder Host unterscheiden. Absicht vor Nebenwirkungen speichern; Ergebnisse vor Wiederholung beobachten und abgleichen. Kontrolle und Verifier vor Agent und Kandidatencode schützen. Unklarheit blockiert Fortschritt statt Erfolg zu erfinden.


## Aktuelle Bereitstellung und Abhängigkeitsrichtung
Python 3/SQLite für Kontrollschicht gewählt. Generische Prozessüberwachung unter SDM/Adapter; Anbieterprotokoll darf nicht in Scheduler/Store durchsickern. Entwicklung, unabhängige Verifikation und Remote-/CI-Ziele getrennt begrenzte Identitäten. Expliziter Managerinterpreter und Projektumgebung. Zunächst kleine modulare Linux-Anwendung, keine verteilte Dienstarchitektur. Erster Schnitt integriert echten Codex und normale Prozesse; nur gezielte Fixtures. UFC zuerst, fake-time-Remote-Tests danach. Reuse-Entscheidungen fokussiert.

```mermaid
flowchart TD
  H[Menschliche Freigabe] --> M[SDM Python Kontrolle]
  M --> D[(SQLite Zustand)]
  M --> A[Agentenvertrag]
  A --> C[Codex Adapter]
  A -. spaeter .-> Q[Weiterer Adapter]
  M --> E[Generischer Executor]
  C --> E
  Q --> E
  E --> W[Begrenzte Projektausfuehrung]
  M --> V[Unabhaengige Verifikation]
  V --> T[Lokal oder spaeter Remote Ziel / CI]
  T --> D
```
Pfeile zum Zustand sind logische Nachweisaufnahme, kein direktes Workerschreibrecht. Migration, Besitz und Installationsdaten von Projektdaten trennen. Siehe [Entwicklungsumgebungen](DEVELOPMENT-ENVIRONMENTS.de.md), [Lebenszyklus](../operations/INSTALLATION-LIFECYCLE.de.md) und [Implementierungsbriefing](../strategy/IMPLEMENTATION-BRIEF.de.md).
