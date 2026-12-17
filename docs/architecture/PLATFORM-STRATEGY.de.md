# Plattformstrategie

[English](PLATFORM-STRATEGY.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Anfangsumfang
Linux ist einziges erstes Laufzeit- und Evaluierungsziel. Rocky/AlmaLinux, openSUSE und Debian/Ubuntu vorgesehene Familien; zuerst verfügbaren Referenzhost testen, keine Supportbehauptung. In Wegwerf-VM oder auf getrenntem Host testen. Distribution, Kernel, Architektur, Werkzeugversionen und Umgebungsfingerabdruck erfassen.

Kontrollhost, Ausführungsworker und Build-/Test-Zielplattform unterscheiden. OS-spezifische Prozessgruppen, Dateisystemsemantik, Identitäten, Sandbox- und Quota-Mechanismen hinter Ausführungsschnittstellen halten. Fähigkeiten ausdrücklich ausweisen; nicht unterstützte Limits dürfen nicht stillschweigend entfallen.

## Langfristige Ziele
Windows und macOS einschließlich ausgewählter älterer Versionen bleiben Architekturziele. Linux-Kontrollhost kann später kompatible Remote-Worker beauftragen. Nicht mehr unterstützte OS benötigen explizites Risikoreview und Isolation; keine Behauptung gleichwertiger Kontrollen auf allen OS.

## Entscheidungskriterien
Python 3 und SQLite gewählt; Dienst, Paketierung und Isolation nach realem Aufwand, Recovery und Durchsetzbarkeit vergleichen. GUI/Cluster zurückstellen.


## Umfang Stufe 1
Ein lokaler Linux-Kontrollhost und echter Codex, standardmäßig ein aktiver Job, CLI und dokumentierter Dienstbetrieb. Mock allein keine Lieferung. SQLite gewählt; systemd-Dienst Entwurfsansatz; genaue Mechanismen prüfen. Kein Remote-Worker, plattformübergreifende Laufzeit oder verteilter Speicher für ersten Pilot erforderlich.

## Aktuelle Zielstrategie
Siehe [Entwicklungsumgebungen](DEVELOPMENT-ENVIRONMENTS.de.md). Unabhängige Kontrollruntime, Projektkonten/-pfade, Linux-Familien und spätere fake-time-Remote-Tests. Kein eigener Mock. Remote-Tests blockieren erste UFC-Nutzung nicht. Windows/macOS später.
