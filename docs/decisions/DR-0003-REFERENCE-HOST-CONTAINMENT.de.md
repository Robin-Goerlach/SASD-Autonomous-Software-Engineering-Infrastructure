# DR-0003 — Referenzhost und Isolationsgrenze

[English](DR-0003-REFERENCE-HOST-CONTAINMENT.md)

Datum: 17.12.2026. Status: **vorgeschlagen — Eigentümerentscheidung und Referenzhost-Nachweis offen**. Kein ADR und keine Freigabe zur Installation, Konfiguration, Agentenausführung oder Datenübertragung. Kontext: M00/M01+M02, AC-06, AC-09, [Sicherheitskonzept](../security/SECURITY-CONCEPT.de.md).

## Erforderliche Entscheidung

Entbehrlichen Linux-Referenzhost und mögliche Ausführungsgrenze für den ersten realen Vertikalschnitt auswählen. Die aktuelle Entwicklertestumgebung nutzt supervisord als PID 1, einen nur lesenden Cgroup-v2-Mount und kein Codex im PATH. Sie kann weder die erforderliche Isolation noch das installierte CLI-Protokoll nachweisen. Weitere reine Offline-Bausteine allein erfüllen AC-09 nicht.

## Alternativen und Empfehlung

| Option | Vorteile | Einschränkungen |
| --- | --- | --- |
| Dedizierte entbehrliche Linux-VM mit systemd/Cgroups v2 | Reproduzierbarer Testhost, einfach entfernbar, kein Zugriff auf Produktivdatenträger | Genehmigte Einrichtung und verifizierte Grenze innerhalb der VM erforderlich; Cgroups steuern Ressourcen, keine Dateisystem- oder Netzwerksandbox |
| Genehmigter vorhandener isolierter Linux-Laborhost | Wiederverwendung vorhandener Ressourcen | Gleichwertiger Datenschutz, getrennte Identitäten, Isolation, Grenzen und Recovery nachzuweisen; kein Produktivhost |
| Containerbasierter Worker | Mögliche zusätzliche Isolation/Reproduzierbarkeit | Separate Prüfung von Runtime, Rechten, Mounts, Netzwerk und Hostintegration erforderlich |
| Unisolierter lokaler Prozess oder keine Hostmaßnahme | Keine Provisionierung | Unisolierte Ausführung unzulässig; ohne Maßnahme bleibt Agenten-Dispatch gesperrt |

Empfehlung: entbehrliche VM mit unterstützter Linux-Distribution (Debian oder Rocky Linux als Kandidaten), systemd/Cgroups v2 als Prozessüberwachungs-/Ressourcenmechanismus evaluieren. Tatsächliche Dateisystem-/Netzwerkgrenze und eng genehmigte Identitätsdelegation benötigen weiterhin Freigabe und Negativtests; kein Root-Daemon, unbeschränktes sudo, breite Mounts oder Anbieterzugangsdaten durch diese Entscheidung freigeben. Keine neuen Abhängigkeiten oder Hoständerungen vorgenommen. Ressourcen erst nach Hostprüfung abschätzen. Keine neuen Produktivdienste oder kostenpflichtigen Anbieteraufrufe. Scheitert diese Option, vor weiterer betrieblicher Integration Alternativen erneut prüfen.

## Zuerst lesende Nachweise erfassen

Aus vertrauenswürdigem aktuellem ASEI-Checkout auf dem vorgesehenen Referenzhost als normaler Benutzer:

```bash
git rev-parse HEAD
python3 -I -B tools/check_reference_host.py
```

Wenn Codex bereits aus vertrauenswürdiger Quelle installiert ist, nur lokale Schnittstelle prüfen:

```bash
codex --version
codex exec --help
```

Ausgabe vor Weitergabe prüfen; private Pfade, Zugangsdaten und irrelevante Konfiguration weglassen. Fehlendes Codex oder fehlerhafter Befehl ist Befund, keine Freigabe zur Installation oder Hoständerung. False-Dispatch-Flag im Bericht ist erwartet. Keine Anmeldung, Auftragsausführung, Anbieteraufrufe oder privilegierten Befehle verlangt.

## Erforderliche Nachweise vor erstem realen Agenten

- Eigentümerfreigabe für Umfang, konkreten Host und Backend; wirksame Nicht-root-Worker-, Kontroll- und Prüfertrennung; geschützte Runtime, genehmigtes Programm/Profil und tatsächliche CLI-Kompatibilität; keine unbeschränkten Rechte oder weitreichenden gemeinsamen Credentials.
- Tatsächliche Dateisystem- und Netzwerk-Verweigerungstests mit synthetischen Daten, einschließlich fremdem Arbeitsbereich, Datenbank, Prüfkriterien und Kontrollruntime; keine physischen Datenträger oder Produktivmounts. Genehmigten Datenfluss und begrenzte Anbieteridentität separat prüfen.
- Prozessbaum- und Ressourcendurchsetzung, einschließlich Nachkommenlebensdauer nach Elternende, Beendigung/Abbruch und Recovery nach Unterbrechung. Ungeklärte Absicht nicht allein aufgrund eines Exit-Codes freigeben.
- Beim Start aktuelle gebundene Freigabe, exakten Befehl/Prompt/Profil, wirksamen Arbeitsbereich und Identität ohne ungeschütztes Prüf-Nutzungs-Zeitfenster erneut validieren. Dauerhafte Beobachtungen an tatsächlichen Versuch binden.
- Mit harmlosem normalem Prozess und danach separat genehmigtem harmlosen realen Codex-Auftrag verifizieren; unabhängige geschützte Abnahmeprüfungen und Eigentümerreview. Exakten Kandidaten, Umgebung, Befehle, beobachtete Ergebnisse und Restgrenzen dokumentieren.

Eigentümerentscheidung noch offen; Annahme vor entsprechender Implementierung/Konfiguration und betrieblicher Nutzung dokumentieren. Lesende Prüfung und begrenzte unabhängige Entwicklungsarbeit können fortgesetzt werden. Kein Termin für reale Ausführung prognostizieren, solange Hostnachweise fehlen.
