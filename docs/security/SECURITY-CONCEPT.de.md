# Sicherheitskonzept

[English](SECURITY-CONCEPT.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Schutzgüter und Trennung
Policy-/Freigabedaten, Credentials, Quell- und Kundendaten, Jobzustand, Prüfkriterien, Buildartefakte und Release-Credentials schützen. Default-deny. Kontroll-, Entwicklungs- und Verifieridentitäten trennen; keine weitreichenden gemeinsamen Credentials. Worktrees sind nur organisatorische Trennung.

## Kontrollanforderungen
- Exakten Arbeitsbereich, Werkzeuge, Netzziele und Dauer autorisieren. Außerhalb von Modellprompts durchsetzen.
- Nicht-root-Ausführung, begrenzte Credentials, minimale Mounts, Prozess-/Ressourcenlimits und isolierte Netzregeln.
- Kandidatenbuilds und Tests als nicht vertrauenswürdige Ausführung behandeln. Kriterien und Nachweisspeicher für Agent schreibgeschützt.
- Geheimnisse außerhalb von Logs/Manifesten speichern. Redaktion und begrenzte Aufbewahrung; Integrität und Zugriff schützen.
- Prüfungen und Freigaben an Artefakt/Revision binden; bei wesentlicher Änderung widerrufen.
- Unerwartete Rechte und nicht unterstützte Kontrollen verweigern; kritische Operationen fail-closed.
- Notabschaltung und unabhängiges Vorfallsreview; keine autonomen Kontrollschichtupdates.

## Validierung
Vor echten Agenten verweigerten Fremdarbeitsbereichszugriff, Schreibschutz des Kontrollspeichers, Netzgrenzen, geschützte Kriterien, Abbruch und Limitdurchsetzung in Wegwerfumgebung demonstrieren. Exakte Konfiguration und Bedrohungsannahmen dokumentieren. Container-/VM-Wahl offen; keine validierte Grenze behauptet.

