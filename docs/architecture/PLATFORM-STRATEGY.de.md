# Plattformstrategie

[English](PLATFORM-STRATEGY.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Anfangsumfang
Linux ist einziges erstes Laufzeit- und Evaluierungsziel. Debian ist vorgeschlagene Referenz, keine Mindestversionszusage. In Wegwerf-VM oder auf getrenntem Host testen. Distribution, Kernel, Architektur, Werkzeugversionen und Umgebungsfingerabdruck erfassen.

Kontrollhost, Ausführungsworker und Build-/Test-Zielplattform unterscheiden. OS-spezifische Prozessgruppen, Dateisystemsemantik, Identitäten, Sandbox- und Quota-Mechanismen hinter Ausführungsschnittstellen halten. Fähigkeiten ausdrücklich ausweisen; nicht unterstützte Limits dürfen nicht stillschweigend entfallen.

## Langfristige Ziele
Windows und macOS einschließlich ausgewählter älterer Versionen bleiben Architekturziele. Linux-Kontrollhost kann später kompatible Remote-Worker beauftragen. Nicht mehr unterstützte OS benötigen explizites Risikoreview und Isolation; keine Behauptung gleichwertiger Kontrollen auf allen OS.

## Entscheidungskriterien
Python/Go/andere Implementierungen, SQLite oder dauerhafte Workflow Engines, systemd/cgroups und VM-/Containerisolation anhand gemessenem Bedarf, Recovery-Semantik, Durchsetzbarkeit und Wartbarkeit vergleichen. Phase 0 schreibt keine Sprache oder Isolationstechnologie vor. Cluster und GUI erst bei nachgewiesenem Bedarf.


## Umfang Stufe 1
Ein lokaler Linux-Kontrollhost und echter Codex, standardmäßig ein aktiver Job, CLI und dokumentierter Dienstbetrieb. Mock allein keine Lieferung. systemd-Dienst und SQLite-Queue sind Entwurfsansätze; fokussiert Alternativen prüfen. Kein Remote-Worker, plattformübergreifende Laufzeit oder verteilter Speicher für ersten Pilot erforderlich.
