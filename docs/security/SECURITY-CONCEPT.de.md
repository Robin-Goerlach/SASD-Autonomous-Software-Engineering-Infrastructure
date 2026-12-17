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


## Zusätzliche Kontrollen
Kontroll-Python/Umgebung explizit und vor Projektstartup/PATH geschützt; Projektkonto allein keine Isolation. Minimalen Ausführungsmechanismus für Identitätsdelegation freigeben, kein unbeschränktes sudo/Rootdienst. Executable, argv, cwd, Umgebung, Prozessbaumlimits und tatsächlichen Abbruch prüfen; Logs begrenzen/redigieren. Kein Agentenzugriff auf DB, Installinventar, geschützte Tests/Prüfercredentials. Adapter-/Anbieterwahl vertrauenswürdige Konfig, kein beliebiges Repo-Programm; Datentransfer/Credentials je Anbieter begrenzt. Remoteziele: Hostidentität, genehmigtes Artefakt, eingeschränkten User prüfen, keine beliebigen privilegierten Befehle/reale Datenträger im UFC-Pilot. Migration/Uninstall: Dispatch sperren/abgleichen, Besitz prüfen, kein Symlinktraversal, Projekte/gemeinsame Pakete erhalten, konsistente Backups schützen, kein Doppelbesitz. Selbstentwicklung getrennten Kandidaten/menschliches Deployment. Siehe [Lebenszyklus](../operations/INSTALLATION-LIFECYCLE.de.md), [Umgebungen](../architecture/DEVELOPMENT-ENVIRONMENTS.de.md).


## Laufzeitidentität und erste Hostprüfung (17.12.2026)

Das Modul runtime_identity liefert begrenzte lesende Beobachtungen zu Dateidigest, Eigentümer und Modusbits. Es verweigert Symlink-Pfadbestandteile, unerwartete Eigentümer, unsichere Schreibmodi, Hardlinks und beobachtete Dateiveränderungen während der Digestbildung. Es etabliert keine vollständige Ausführungsidentität oder Sandbox: tatsächliche ACLs, Mount-Policy, Dateifähigkeiten, Abhängigkeiten, effektive Benutzerrechte und das Zeitfenster zwischen Prüfung und Nutzung bleiben offen. Kein Dispatcher angebunden. Siehe [Entwicklernachweis](../components/sdm/FIRST-INCREMENT.de.md) und vorgeschlagenes [DR-0003](../decisions/DR-0003-REFERENCE-HOST-CONTAINMENT.de.md). Alle betrieblichen Schutzanforderungen bleiben verbindlich.
