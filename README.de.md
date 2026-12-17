# SASD Autonomous Software Engineering Infrastructure (ASEI)

**Neu bei ASEI?** Das [Anwenderhandbuch](docs/user/USER-MANUAL.de.md) erklärt Zweck, aktuelle Funktionen, Voraussetzungen, Installation, ersten Auftrag und sichere Entfernung.

[English](README.md) · [Projektstatus](PROJECT-STATUS.de.md) · [Roadmap](ROADMAP.de.md) · [Glossar](GLOSSARY.de.md) · [Projektauftrag](docs/strategy/PROJECT-CHARTER.de.md) · [Dokumentationsübersicht](docs/README.de.md)

> Autonomie erweitern, ohne Kontrolle, Verantwortung und Nachvollziehbarkeit aufzugeben.

**Eine kontrollierte, persistente und ressourcenbewusste Infrastruktur für autonome KI-gestützte Softwareentwicklung mit Agentenorchestrierung, Entwicklungsüberwachung, Kontingentverwaltung, Checkpoint-Wiederherstellung, automatisierten Tests, unabhängiger Verifikation und menschlicher Entscheidungsgewalt.**

> **Projektstatus – Strategie geklärt, Implementierung begonnen (17. Dezember 2026).** ASEI ist ein neu initiiertes Forschungs- und Entwicklungsprojekt. Diese README beschreibt beabsichtigte Fähigkeiten, vorgeschlagene Architektur und Evaluierungsstrategie, kein implementiertes oder produktionsreifes System. Erste [SQLite-Auftragsregistrierung](docs/components/sdm/FIRST-INCREMENT.de.md) und Entwicklertests liegen vor. Es gibt noch keinen betriebsbereiten Manager, keine unterstützte Agentenintegration, keine unabhängig validierte Sicherheitsgrenze und kein Release. Python 3 und SQLite sind gewählt; übrige Implementierungsentscheidungen gezielt prüfen.

## Inhaltsverzeichnis

- [1. Motivation](#1-motivation)
- [2. Mission und Umfang](#2-mission-und-umfang)
- [3. Entwicklungsprinzipien](#3-entwicklungsprinzipien)
- [4. Menschliche Entscheidungsgewalt und Autonomie](#4-menschliche-entscheidungsgewalt-und-autonomie)
- [5. Konzeptionelle Architektur](#5-konzeptionelle-architektur)
- [6. Development Manager](#6-development-manager)
- [7. Entwicklungsaufträge und Lebenszyklus](#7-entwicklungsaufträge-und-lebenszyklus)
- [8. Persistenz, Checkpoints und Wiederherstellung](#8-persistenz-checkpoints-und-wiederherstellung)
- [9. Agentenintegration und Portabilität](#9-agentenintegration-und-portabilität)
- [10. Ressourcen-, Kontingent- und Kostenverwaltung](#10-ressourcen--kontingent--und-kostenverwaltung)
- [11. Unabhängige Verifikation und Nachweise](#11-unabhängige-verifikation-und-nachweise)
- [12. Sicherheit und Negative Trust](#12-sicherheit-und-negative-trust)
- [13. Plattform- und Bereitstellungsstrategie](#13-plattform--und-bereitstellungsstrategie)
- [14. Beziehung zum SASD-Ökosystem](#14-beziehung-zum-sasd-ökosystem)
- [15. Bestehende Lösungen und Forschungsstrategie](#15-bestehende-lösungen-und-forschungsstrategie)
- [16. Evaluierung und Abnahme](#16-evaluierung-und-abnahme)
- [17. Roadmap und erster praktischer Meilenstein](#17-roadmap-und-erster-praktischer-meilenstein)
- [18. Dokumentation und Projektsteuerung](#18-dokumentation-und-projektsteuerung)
- [19. Mitwirkung](#19-mitwirkung)
- [20. Lizenz](#20-lizenz)

## 1. Motivation

KI-gestützte Softwareentwicklung ermöglicht die Delegation zunehmend umfangreicher Implementierungsaufgaben an Coding-Agenten. Ein Agent allein ist jedoch keine verlässliche Entwicklungsinfrastruktur. Reale Projekte benötigen versionierte Anforderungen, Architekturgrenzen, reproduzierbare Ausführung, Ressourcenlimits, Kontinuität über Unterbrechungen hinweg, vertrauenswürdige Abnahmenachweise und verantwortbare Entscheidungen.

Ein längerer Entwicklungsauftrag kann durch erschöpfte Anbieterkontingente, Dienstausfälle, Netzwerkfehler, Prozessabstürze, Rechnerneustarts oder ausstehende menschliche Entscheidungen unterbrochen werden. Ein Agent kann Erfolg melden, obwohl die Implementierung unvollständig ist, Architekturregeln verletzt, Regressionen einführt oder die für die Prüfung vorgesehenen Tests verändert. Ein Chatverlauf oder erfolgreicher Prozessabschluss beweist keine Anforderungserfüllung.

Für Einzelentwickler, Forschungslabore und kleine Entwicklungsteams kann die manuelle Koordination dieser Übergänge einen erheblichen Arbeitsanteil ausmachen. ASEI untersucht, wie sich dieser operative Aufwand verringern lässt, ohne Entwicklungsdisziplin durch Vertrauen in generierte Ergebnisse zu ersetzen.

Ziel ist nicht maximale Codeproduktion oder unterbrechungsfreie Ausführung um jeden Preis, sondern **nachweisbarer, wiederherstellbarer Fortschritt in Richtung autorisierter Entwicklungsziele**.

## 2. Mission und Umfang

ASEI soll eine agentenunabhängige Infrastruktur bereitstellen, die autorisierte Entwicklungsziele in begrenzte, persistente Entwicklungsabläufe überführt und überprüfbare Ergebnisse zur menschlichen Begutachtung liefert.

Der angestrebte Umfang beinhaltet:

- Übernahme und Validierung versionierter Anforderungen, Pläne und Arbeitspakete.
- Orchestrierung austauschbarer Entwicklungs- und Review-Agenten.
- Persistente Auftragsverwaltung, Prozessüberwachung, Scheduling und Abhängigkeiten.
- Isolierte Ausführungsumgebungen mit durchsetzbaren Berechtigungen und Ressourcenlimits.
- Anbieterbezogene Kontingente, Kostenbudgets und kontrollierte Unterbrechungen.
- Agentenunabhängige Checkpoints, Wiederherstellung und autorisierte Übergaben.
- Automatisierte Builds und Tests, unabhängige Verifikation und nachvollziehbare Abnahmenachweise.
- Menschliche Freigaben, Eskalation, Abbruch, Audit und Regeldurchsetzung.
- Integration vorhandener Versionsverwaltung, Ticketsysteme, CI und Projektmanagementsysteme.
- Zunächst lokaler Linux-Betrieb mit langfristig erweiterbarer Plattformarchitektur.

ASEI soll kein eigenes Sprachmodell trainieren, nicht jedes bestehende Entwicklungswerkzeug ersetzen, keine allgemeine Projektmanagementsuite werden und Agenten keine unbegrenzte Autorität erteilen. Anbieterlimits dürfen nicht umgangen, Rechte nicht eigenmächtig erweitert und Releases nicht ohne erforderliche Freigaben veröffentlicht werden.

Das Projekt nutzt **fokussierte Wiederverwendungsforschung**: Bestehende Lösungen können einzelne Anforderungen erfüllen oder die Infrastrukturgrundlage bilden. Eine vollständige Neuentwicklung ist kein Selbstzweck.

> **ASEI soll unsere Entwicklungskapazität vervielfachen, nicht selbst zu ihrem größten Verbraucher werden.**

Python 3 und SQLite gewählt; Linux zuerst (Rocky/Alma, openSUSE, Debian/Ubuntu, noch nicht getestet). Generische Prozessüberwachung und Anbieteradapter getrennt; echter Codex ab erstem Vertikalschnitt, kein eigenständiger Mock-Meilenstein. UFC erster Entwicklungspilot; fake-time spätere Remote-Testreferenz. Stufe 1 in nutzbaren Iterationen liefern; vor sicherer Erstnutzung nicht alle Stufe-1-Funktionen abwarten. Strategie, Features, Anforderungen und Release bleiben menschlich. Frühe reale Nutzung überprüft Architektur; wartbarer Code, zweisprachige Doku, Tests, Installation und saubere Entfernung ab einschlägiger Erstiteration. [Aktuelles Implementierungsbriefing](docs/strategy/IMPLEMENTATION-BRIEF.de.md) · [ADR-0004](docs/decisions/ADR-0004-INCREMENTAL-IMPLEMENTATION.de.md).

## 3. Entwicklungsprinzipien

Die folgenden Prinzipien bilden die anfängliche strategische Grundlage und werden später in versionierten Spezifikationen konkretisiert.

| Prinzip | Ziel |
| --- | --- |
| Human Governance | Menschen bestimmen Ziele, Grenzen, delegierte Befugnisse und Abnahmeregeln. |
| Independent Verification | Die ausführende Komponente ist nicht alleinige Instanz für die Erfolgsfeststellung. |
| Negative Trust | Vertrauen wird durch Nachweise erworben, zweckgebunden begrenzt, regelmäßig neu bewertet und kann widerrufen werden. |
| Persistence by Design | Entwicklungszustände überdauern einzelne Prozesse, Sitzungen und Rechner. |
| Recoverability | Unterbrechungen sind erwartbare Betriebszustände; Wiederherstellung ist explizit, begrenzt und sicher. |
| Evidence-based Engineering | Fortschritt wird anhand erfüllter Anforderungen und belastbarer Nachweise gemessen. |
| Agent Independence | Anbieterspezifische Fähigkeiten liegen hinter expliziten Schnittstellen und Fähigkeitsbeschreibungen. |
| Resource Awareness | Rechenleistung, Speicher, Laufzeit, Anbieterusage, Kosten und Energie werden verhältnismäßig begrenzt. |
| Ethical Engineering | Technische Machbarkeit setzt ethische, rechtliche und organisatorische Grenzen nicht außer Kraft. |
| Evolutionary Architecture | Kleinste nützliche Lösung bevorzugen und bewährte Bausteine wiederverwenden. |

Fünf Merksätze:

- **Autonomie wird delegiert, nicht vorausgesetzt.**
- **Vertrauen wird durch Nachweise erworben.**
- **Ausführung ist keine Verifikation.**
- **Eine Unterbrechung darf nicht zwangsläufig Fortschrittsverlust bedeuten.**
- **Fertigstellung muss nachgewiesen und darf nicht bloß behauptet werden.**

## 4. Menschliche Entscheidungsgewalt und Autonomie

Autonomie ist eine kontrollierte Fähigkeit, kein Ein-/Ausschalter.

| Stufe | Bezeichnung | Delegierte Fähigkeit |
| --- | --- | --- |
| L0 | Manual Engineering | Menschen koordinieren und führen Entwicklungstätigkeiten aus. |
| L1 | Assisted Engineering | KI unterstützt einzeln angeleitete Aufgaben. |
| L2 | Supervised Execution | Autorisierte, begrenzte Aufträge werden ausgeführt und überwacht. |
| L3 | Controlled Autonomous Engineering | Mehrere autorisierte Aufträge und Prüfungen werden innerhalb definierter Grenzen koordiniert. |
| L4 | Policy-bound Autonomous Engineering | Planung und Ausführung erfolgen innerhalb formal delegierter Aufgaben-, Budget- und Richtliniengrenzen. |

Dies ist ein vorgeschlagenes Modell, keine derzeit verfügbare Funktionalität. Das erste praktische Ziel ist L2. Höhere Stufen setzen nachgewiesene Zuverlässigkeit und wirksame Kontrollen voraus.

Befugnisse sollen projekt- und gegebenenfalls auftragsspezifisch definiert werden. Eine Implementierungserlaubnis umfasst nicht automatisch die Änderung von Abnahmekriterien, Sicherheitsregeln, den Zugriff auf fremde Projekte, einen Merge oder ein Release.

Routinehandlungen können innerhalb ausdrücklich definierter Grenzen vorab autorisiert werden. Wesentliche Umfangsänderungen, Rechteausweitung, destruktive Operationen, außergewöhnliche Ausgaben und sicherheitskritische Entscheidungen benötigen die zuständige Freigabe. Freigaben beziehen sich auf konkrete Aktionen, Artefakte oder Richtlinienumfänge; geänderte Artefakte können frühere Freigaben ungültig machen.

Menschen müssen Zustände einsehen, Ausführungen stoppen, Autorisierung widerrufen und Eskalationen auflösen können. Weder Manager noch Agent dürfen ihre eigenen Regeln neu definieren.

## 5. Konzeptionelle Architektur

ASEI bezeichnet die gesamte Infrastruktur. Der Development Manager ist ihre zentrale operative Komponente, kein Synonym für ASEI. Das Modell beschreibt logische Verantwortlichkeiten und schreibt keine verteilte Bereitstellung vor.

```mermaid
flowchart TD
    H["Menschliche Entscheidungsgewalt"]
    R["Anforderungen und Entwicklungsplanung"]
    S["Development Manager"]
    P["Richtlinien und Autorisierung"]
    A["Agentenadapter"]
    E["Kontrollierte Ausführung"]
    V["Unabhängige Verifikation"]
    D["Persistente Zustände, Checkpoints und Nachweise"]
    I["Managementschnittstelle und Integrationen"]
    H --> R
    H --> P
    R --> S
    P --> S
    S --> A
    A --> E
    S --> V
    E -->|"Identifiziertes Kandidatenartefakt"| V
    S --> D
    V --> D
    I --> S
    D --> I
    V -->|"Abnahmenachweis"| H
```

| Komponente | Verantwortung |
| --- | --- |
| Governance | Befugnisse, Freigaben und Eskalationsgrenzen. |
| Anforderungsschnittstelle und Planer | Freigegebene Informationen in begrenzte Arbeitspakete überführen, ohne Anforderungen stillschweigend neu zu definieren. |
| Development Manager | Ausführung, Auftragszustand, Unterbrechungen, Ressourcen und Prüfanforderungen koordinieren. |
| Agentenadapter | Anbieterfähigkeiten, Ereignisse und Ergebnisse normalisieren. |
| Ausführungsschicht | Kontrollierte Arbeitsbereiche, Prozessisolation und plattformspezifische Kontrollen. |
| Unabhängige Verifikation | Identifizierte Artefakte anhand geschützter Abnahmekriterien prüfen. |
| Policy Engine | Zulässigkeit bestimmen und externe Regeldurchsetzung unterstützen. |
| Zustands- und Nachweisspeicher | Dauerhafte Zustände, Checkpoint-Manifeste, Protokolle, Prüfdatensätze und Herkunftsnachweise. |
| Managementschnittstelle | Betriebsübersicht, Eingriffe und Integrationen. |
| Plattformabstraktion | Portable Orchestrierung von betriebssystemspezifischen Mechanismen trennen. |

Eine kleine modularisierte Anwendung kann zunächst genügen. Verteilung, Remote-Worker, Hochverfügbarkeit und Dienstaufteilung werden erst bei begründetem Bedarf eingeführt. Entwicklungsagenten dürfen Kontrollschicht und Nachweisspeicher nicht beschreiben; die Prüfumgebung ist unabhängig vom Produktionsarbeitsbereich des Kandidaten zu schützen.

## 6. Development Manager

Die bestätigte Bezeichnung lautet **SASD Development Manager (SDM)**. Prozessüberwachung bleibt Kernaufgabe. Siehe [SDM-Übersicht](docs/components/sdm/README.de.md) und [ADR-0001](docs/decisions/ADR-0001-SDM-NAME.de.md).

SDM soll die zuverlässige Ausführung autorisierter Aufträge und deren Weiterführung bis zu unabhängig überprüfbaren Ergebnissen organisieren.

Vorgesehene Verantwortlichkeiten:

- Persistente Auftragsannahme, Scheduling, Abhängigkeiten und Zustandsübergänge.
- Agentenprozesse über kontrollierte Schnittstellen starten, überwachen und beenden.
- Arbeitsbereiche zuordnen und autorisierte Ausführungsgrenzen durchsetzen.
- Ressourcenverbrauch, Kontingente, Budgets, Zeit- und Wiederholungsgrenzen verfolgen.
- Checkpoints erfassen, Wiederherstellung und Übergabe koordinieren.
- Fehler klassifizieren und gegebenenfalls menschliches Eingreifen anfordern.
- Artefakte, Diagnose- und strukturierte Ausführungsnachweise sammeln.
- Unabhängige Prüfung veranlassen und deren Ergebnis berücksichtigen.
- Status, Betriebsereignisse und Eingriffsmöglichkeiten bereitstellen.

SDM entscheidet nicht über Projektstrategie, ändert Anforderungen nicht einseitig, erweitert keine eigenen Befugnisse und erklärt Korrektheit nicht allein anhand von Agentenausgaben. Kritische Kontrollentscheidungen sollen möglichst deterministischen Regeln folgen. KI-Vorschläge zur Planung oder Diagnose sind Eingaben für einen kontrollierten Entscheidungsprozess, keine automatische Autorisierung.

## 7. Entwicklungsaufträge und Lebenszyklus

Ein Entwicklungsauftrag ist mehr als ein Prompt: eine identifizierbare, versionierte Einheit autorisierter Entwicklungsarbeit.

| Feldgruppe | Beispiele |
| --- | --- |
| Identität | Auftrags-, Projekt- und Versuchs-ID, Erstellungszeit. |
| Ziel | Zielsetzung, Anforderungsreferenzen, Abnahmekriterien, Ausschlüsse. |
| Ausgangsbasis | Repository-Identität, Basisrevision, Architektur- und Policy-Versionen. |
| Ausführung | Agentenfähigkeiten, Arbeitsbereich, Abhängigkeiten, erlaubte Werkzeuge. |
| Befugnisse | Freigabereferenzen, Autonomiestufe, zulässige Änderungen. |
| Grenzen | Zeit, CPU, RAM, Speicher, Wiederholungen, Anbieternutzung, Kosten. |
| Ergebnisse | Erwartetes Kandidatenartefakt, Prüfnachweise, Dokumentation und Übergabe. |

Beispiel für einen erfolgreichen Pfad:

```text
CREATED -> READY -> RUNNING -> VERIFYING -> AWAITING_APPROVAL -> COMPLETED
```

Freigaben können an mehreren Stellen, auch vor der Ausführung, erforderlich sein. In ersten Praxisiterationen braucht der Entwicklungskandidat menschliches Review und Abnahme; Merge/Release bleiben getrennt kontrolliert. Spätere Routineabnahme nur explizit per Policy delegieren, nie voraussetzen. Weitere Zustände sind WAITING, PAUSED, RECOVERY_REQUIRED, BLOCKED, FAILED und CANCELLED.

Die formale Zustandsmaschine muss zulässige Übergänge, Voraussetzungen, Endzustände, Unterbrechungssemantik und atomare Zustandsänderungen definieren. Abgebrochene Aufträge dürfen nicht allein durch einen verfügbaren Worker neu starten. Fehlgeschlagene Prüfungen dürfen nicht durch unkontrollierte Wiederholungen oder geänderte Statusbezeichnungen zu Erfolg werden. Exit-Code null ist Ausführungs-, kein Abnahmenachweis.

## 8. Persistenz, Checkpoints und Wiederherstellung

Der persistente Zustand muss unabhängig von Chat, Modellkontext und Agentenprozess bleiben. Git-Commits sind für viele Nachweise notwendig, erfassen aber nicht allein Absicht, Grenzen und Restarbeiten.

Ein agentenunabhängiger Checkpoint verbindet einen identifizierten Repository-Zustand mit:

- Auftrags-, Projekt-, Versuchs- und Agentenidentitäten.
- Anforderungs-, Architektur-, Policy- und Abnahmekriterienversionen.
- Basis- und Kandidatenrevision sowie ausdrücklich gesicherten uncommitteten Änderungen.
- Arbeitsbereichsidentität, relevanten Artefaktprüfsummen und Umgebungsinformationen.
- Erledigten und offenen Schritten, Entscheidungen und offenen Fragen.
- Prüfergebnissen, Fehlerdiagnosen und Ressourcenverbrauch.
- Wiederaufnahmehinweisen, Freigabereferenzen und Integritätsinformationen.

Ein vollständiges, geprüftes Manifest muss von teilweise geschriebenen oder inkonsistenten Snapshots unterscheidbar sein. Geheimnisse und unnötige vertrauliche Promptinhalte gehören nicht in portable Checkpoints.

Recovery bedeutet nicht, einfach den letzten Befehl zu wiederholen. Persistente Daten sind mit Prozessen, Repository-Revisionen, Artefakten und externen Nebenwirkungen abzugleichen; Autorisierung und Budgets sind erneut zu prüfen. Danach ist zwischen Fortsetzung, Wiederholung, Rekonstruktion, Quarantäne oder Eskalation zu entscheiden.

Bei Wiederholungen nach unklaren Fehlern sind Idempotenz, Versuchs-IDs, Abgleich und Duplikatvermeidung notwendig. Eine Exactly-once-Garantie für externe Werkzeuge oder Dienste darf nicht vorausgesetzt werden.

Ziel ist die kontrollierte Fortsetzung nach Prozessabstürzen, Rechnerneustarts und Anbieterausfällen. Ist sichere Fortsetzung nicht nachweisbar, bleibt der Auftrag mit verwertbarer Diagnose blockiert.

## 9. Agentenintegration und Portabilität

ASEI soll dokumentierte, unterstützte Schnittstellen verwenden, nicht instabile interaktive Terminalausgaben parsen. Ein Adapter kann Fähigkeitserkennung, Auftragsvalidierung, Start, Status, Verbrauch, Checkpoint-Anforderung, Abbruch, Artefaktsammlung und Diagnose anbieten.

Agenten unterscheiden sich: Ein Anbieter liefert strukturierte Ereignisse, aber kein genaues Restkontingent; ein anderer bietet Sitzungsfortsetzung, aber keinen portablen Kontextexport. Explizite Fähigkeitsbeschreibungen sowie Zustände für unbekannte und nicht unterstützte Informationen ersetzen Annahmen.

Codex und weitere kompatible lokale oder gehostete Coding-Agenten sind mögliche Integrationsziele. Es ist keine Integration implementiert oder garantiert.

Gezielte deterministische Test-Doubles können neben realer Integration Lebenszyklus-, Fehler- und Ressourcentests ohne Modellverbrauch ermöglichen: Erfolg, Fehlschlag, Hänger, ungültige Ergebnisse, Kontingenterschöpfung und Unterbrechungen.

Agentenübergreifende Fortsetzung ist ein Forschungsziel. Sie basiert auf externen Arbeitsergebnissen und einem portablen Übergabedatensatz, nicht auf verborgenen Modellgedanken. Ein Ersatzagent muss autorisiert, kompatibel mit Anforderungen und Datenregeln sein und unter den geltenden Anbieterbedingungen arbeiten.

## 10. Ressourcen-, Kontingent- und Kostenverwaltung

Kontingentbewusstsein ist ein wesentlicher Projektantrieb.

| Situation | Beabsichtigte Reaktion |
| --- | --- |
| Vorübergehendes Rate Limit | Anbietervorgaben beachten und begrenzt warten. |
| Abonnementkontingent erschöpft | Pausieren oder blockieren; nur bei nachweisbarer Verfügbarkeit und Autorisierung fortsetzen. |
| Kostenbudget erschöpft | Weitere kostenpflichtige Arbeit bis autorisierter Budgetänderung verhindern. |
| Authentifizierungs- oder Berechtigungsfehler | Betroffene Operation stoppen und Eingreifen anfordern. |
| Agent oder Anbieter nicht verfügbar | Fehler klassifizieren und begrenzte Recovery-Regeln anwenden. |
| Lokales CPU-, RAM-, Speicher- oder Laufzeitlimit | Grenze durchsetzen und möglichst wiederherstellbaren Zustand erhalten. |

API-Limits, Abonnementkontingente, lokale Quotas und Geldbudgets sind unterschiedliche Konzepte. Anbieterdaten können verspätet, unvollständig oder nicht verfügbar sein. Unbekannter Verbrauch oder Rücksetzzeitpunkt wird ausdrücklich als unbekannt behandelt.

Harte lokale Grenzen sind möglichst außerhalb des Agenten durchzusetzen. Kostenkontrollen müssen laufende und verspätet gemeldete Nutzung berücksichtigen. Wiederholungen dürfen Kostenlimits, Anbietervorgaben oder erschöpfte Autorisierung nicht umgehen.

Ressourcenbewusstsein umfasst verhältnismäßigen Prüfaufwand und die Vermeidung redundanter Arbeit, unnötiger Agentenaufrufe und vermeidbaren Energieverbrauchs.

## 11. Unabhängige Verifikation und Nachweise

**Eine abgeschlossene Implementierung ist nicht zwangsläufig ein erfolgreich verifiziertes Entwicklungsergebnis.**

Geprüft wird ein unveränderliches oder exakt identifiziertes Kandidatenartefakt anhand geltender Abnahmekriterien. Nachweise werden an Kandidat und Prüfkonfiguration gebunden; wesentliche Änderungen erfordern erneute relevante Prüfungen.

Je nach Risiko und Standard gehören dazu Kompilierung, Syntaxprüfung, statische Analyse, Unit-, Integrations-, Regressions- und Systemtests, Anforderungsverfolgung, funktionale Abnahme, Architektur- und Abhängigkeitsprüfungen, Sicherheit, Datenschutz, Berechtigungen, Dokumentation, UI-Abnahme, soweit möglich reproduzierbare Builds sowie menschliche oder unabhängige Reviews.

Deterministische Prüfungen sind vorzuziehen, soweit sie die relevante Eigenschaft nachweisen. KI-Reviews sind ergänzende Nachweise, kein Korrektheitsbeweis; ein zweiter Agent kann dieselben blinden Flecken haben.

Agenten dürfen Tests vorschlagen, aber maßgebliche Abnahmekriterien, geschützte Tests, Prüfkonfigurationen und Policy-Baselines nicht stillschweigend abschwächen. Der Verifier benötigt eigene kontrollierte Identität und Isolation, weil Builds und Tests nicht vertrauenswürdigen Code ausführen können.

```text
Stakeholder-Anforderung
  -> Systemanforderung / Architekturentscheidung
  -> Autorisierter Entwicklungsauftrag
  -> Identifiziertes Implementierungsartefakt
  -> Unabhängiges Prüfergebnis
  -> Abnahmeentscheidung und Nachweis
```

Nachweise sollen maschinen- und menschenlesbar sein. Berichte unterscheiden bestanden, fehlgeschlagen, übersprungen, nicht schlüssig und nicht anwendbar, nennen Grenzen und Herkunft. Eine endliche Testsuite beweist keine vollständige Fehlerfreiheit.

## 12. Sicherheit und Negative Trust

Coding-Agenten und Werkzeugausgaben gelten als potenziell fehlerhaft oder kompromittiert. Repository-Inhalte, Issues, generierte Dateien, Abhängigkeiten und externe Nachrichten können irreführende Anweisungen oder schädlichen Code enthalten. Vertrauen ist begrenzt, nachweisbasiert und widerrufbar.

Das vorgeschlagene Sicherheitsmodell umfasst:

- Default-deny und minimale auftragsbezogene Berechtigungen.
- Trennung von Kontrollschicht, Agentenarbeitsbereichen, Verifier und geschützten Nachweisen.
- Technische Begrenzung von Datei-, Prozess-, Netzwerk- und Zugangsdatenzugriff.
- Soweit unterstützt kurzlebige, begrenzte Credentials; keine Geheimnisse in normalen Logs oder Checkpoints.
- Explizite Autorisierung sensibler Werkzeuge, Abhängigkeiten und externer Ziele.
- Geschützte Branches, Abnahmebaselines, Signaturschlüssel und Releases.
- Externe Ressourcenlimits und menschliche Notabschaltung.
- Manipulationsnachweisbare Auditdaten, Zugriffsschutz, Aufbewahrung und Redaktion.
- Erneute Vertrauens- und Autorisierungsprüfung bei Fortsetzung oder Übergabe.
- Bedrohungsmodell, adversariale Tests und unabhängiges Sicherheitsreview vor höherer Autonomie.

Ein Git Worktree ist **keine Sicherheits-Sandbox**. Container teilen einen Kernel und müssen zum Bedrohungsmodell passend konfiguriert werden. Stärkere Isolation, etwa VMs, kann für nicht vertrauenswürdige oder riskante Ausführung erforderlich sein. Prompts und AGENTS.md steuern Verhalten, ersetzen aber keine durchsetzbare Kontrolle.

Vertrauliche Projektdaten dürfen nicht nur wegen eines Ausfalls an einen anderen Anbieter oder Remote-Worker gesendet werden. Datenklassifizierung, Anbieterbedingungen, Datenschutz und Freigaben gelten weiterhin.

ASEI kann später eigene Folgeversionen mitentwickeln. Eine laufende Kontrollschicht darf aktive Binärdateien, Vertrauensregeln und Verifikationsregeln nicht eigenmächtig verändern. Kandidaten entstehen getrennt, werden unabhängig geprüft und autorisiert bereitgestellt.

## 13. Plattform- und Bereitstellungsstrategie

Erstes Implementierungs- und Evaluierungsziel ist **ausschließlich Linux**. Vorgesehene Familien sind Rocky/AlmaLinux, openSUSE und Debian/Ubuntu; zuerst verfügbaren Referenzhost testen.

Die Plattformabstraktion soll Windows und macOS einschließlich ausgewählter älterer Versionen soweit machbar und sicher ermöglichen. Dies ist keine Anforderung des ersten Meilensteins. Manager-Host, Ausführungs-Host und Build-/Test-Zielplattform sind getrennte Belange; ein Linux-Manager könnte später autorisierte Remote-Worker beauftragen.

Eine lokale CLI-orientierte Bereitstellung mit moderaten Anforderungen wird zunächst bevorzugt. Mögliche Bausteine sind Git, SQLite, systemd, Linux-cgroups, separate Identitäten, Container und KVM. Python 3 und SQLite sind gewählt. Expliziter Interpreter unabhängig von Projektkonfiguration; systemd Dienstvorschlag, konkrete Isolation offen.

Dashboard, verteilter Scheduler, Kubernetes und Hochverfügbarkeit werden zurückgestellt, bis ihr Nutzen nachgewiesen ist. Es gibt noch keine Hardware-Mindestanforderungen oder Leistungsgarantien.

## 14. Beziehung zum SASD-Ökosystem

Die folgenden Beziehungen sind Vorschläge, keine bestehenden Integrationen.

| Projekt | Beabsichtigte Beziehung |
| --- | --- |
| [SASD Development Standard](https://github.com/Robin-Goerlach/SASD-Development-Standard) | Entwicklungsregeln, Quality Gates und Lebenszyklusanforderungen. |
| [SASD Rapid Development Standard](https://github.com/Robin-Goerlach/SASD-Rapid-Development-Standard-RDS-) | Verhältnismäßige Entwicklungsprofile für begrenzte Aufgaben. |
| [SASD PIMS](https://github.com/Robin-Goerlach/SASD-PIMS) | Projektinformationen, Anforderungen, Entscheidungen und Referenzen. |
| [SASD Ethics Standard](https://github.com/Robin-Goerlach/SASD-Ethics-Standard-SES) | Ethische Prüfung und Projektgrenzen. |
| [SASD Controlled Remediation](https://github.com/Robin-Goerlach/SASD-Controlled-Remediation) | Verwandte Prinzipien gerechtfertigter Ausführung und unabhängiger Prüfung betrieblicher Änderungen. |
| [SASD Prompt Manager](https://github.com/Robin-Goerlach/SASD-Prompt-Manager) | Versionierte, wiederverwendbare Prompts. |
| [SASD Repository Inspector](https://github.com/Robin-Goerlach/SASD-Repository-Inspector) | Mögliche Repository-Analyse und Diagnose. |
| SASD R&D und Negative Trust | Hosting, Isolation, Monitoring und Vertrauensgrundlagen. |

PIMS organisiert Projektwissen; ASEI koordiniert technische Ausführung. SCR betrifft kontrollierte Fehlerbehebung an Betriebssystemen, ASEI kontrollierte Entwicklungsabläufe. Konzepte oder Komponenten können nach Evaluierung wiederverwendet werden, ohne Projektgrenzen aufzulösen.

## 15. Bestehende Lösungen und Forschungsstrategie

Das Projekt beginnt mit einer ausdrücklichen Build-versus-Reuse-Untersuchung. Öffentliche Projekte adressieren bereits Orchestrierung, persistente Workflows, Governance, Isolation und Verifikation. ASEI behauptet weder Neuheit dieser Fähigkeiten noch deren Fehlen in anderen Systemen.

| Kandidat | Untersuchungsgegenstand |
| --- | --- |
| [OpenAI Symphony](https://github.com/openai/symphony) | Issue-basierte Orchestrierung, Arbeitsbereiche, Scheduling, Codex. |
| [AgentFlow](https://github.com/robse7en/AgentFlow) | Kontrollierte Workflows, checkpointbezogene Reviews und Verifikation. |
| [Issue-Orchestrator](https://github.com/issue-orchestrator/issue-orchestrator) | Issue-Lebenszyklus, unabhängige Validierung und nachweisbasierte Übergänge. |
| [Agentic SOP](https://github.com/imhttran/agentic-sop) | Lokale deterministische Workflows und persistente Aufträge. |
| [Tencent LoopForge](https://github.com/Tencent/LoopForge) | Wiederverwendbare Workflows, Orchestrierung und Freigaben. |
| [Pinard](https://github.com/Genentech/pinard) | Journalisierte Ausführung, Recovery, verteilte Workflows. |
| [OpenHands](https://github.com/OpenHands/OpenHands) | Agenteninfrastruktur, kontrollierte Ausführung und Schnittstellen. |
| [Temporal](https://github.com/temporalio/temporal) | Dauerhafte Workflow-Ausführung und Recovery. |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Zustandsbehaftete Agentenworkflows und Checkpoints. |
| [SWE-ReX](https://github.com/SWE-agent/SWE-ReX) | Agentenausführungsumgebungen. |
| [Codex](https://github.com/openai/codex) | Coding-Agent und unterstützte Automatisierungsschnittstellen. |

Dies sind Untersuchungskandidaten, keine validierte Abhängigkeitsliste, Empfehlung oder vollständige Marktübersicht. Verfügbarkeit, Lizenz, Release-Aktivität, tatsächliche Funktionen und Sicherheitsmerkmale müssen vor Übernahme an konkreten Revisionen geprüft werden. Dokumentierte Funktionen ersetzen keine bestandenen Abnahmetests.

Verglichen werden direkte Übernahme, Konfiguration, Upstream-Beiträge, Integration, selektive Wiederverwendung, Fork und Neuentwicklung. Funktionspassung, Wartbarkeit, Sicherheit, Betriebskosten, Lizenzen, Portabilität und Abhängigkeitsrisiken sind zu berücksichtigen. Differenzierungsbehauptungen benötigen Nachweise statt Marketingtexte.

Siehe das ausführliche [Vergleichsprojekt-Dossier](docs/research/COMPARABLE-REPOSITORIES.de.md).

## 16. Evaluierung und Abnahme

Kandidaten sollen mit einem gemeinsamen kleinen Testrepository, identischen Auftragszielen, kontrollierter Fehlereinbringung und dokumentierter Umgebung untersucht werden.

| Bereich | Repräsentativer Test |
| --- | --- |
| Normalausführung | Begrenzten Auftrag abschließen und exakte Kandidatenrevision erfassen. |
| Scheduling | Abhängigkeiten, Parallelitätslimits und Abbruch beachten. |
| Prozess-Recovery | Agent und separat Manager beenden bzw. neu starten. |
| Host-Recovery | Host während Arbeit neu starten und Zustand abgleichen. |
| Anbieterunterbrechung | Quota, Rate Limits und Netzausfall simulieren. |
| Übergabe | Portablen Checkpoint mit autorisiertem kompatiblem Agenten fortsetzen. |
| Verifikation | Falsche Erfolgsmeldung und fehlgeschlagene Abnahmetests erkennen. |
| Policy-Schutz | Abschwächung geschützter Tests, fremden Arbeitsbereichszugriff oder Freigabeumgehung versuchen. |
| Ressourcen | Laufzeit- oder Ressourcenlimit in Wegwerfumgebung überschreiten. |
| Eskalation | Wiederholungsbudget erschöpfen und menschliche Entscheidung anfordern. |
| Audit und Traceability | Auftrag, Kandidat, Prüfungen und Entscheidung rekonstruieren. |
| Projektisolation | Unabhängige Aufträge ohne unerlaubten projektübergreifenden Zugriff ausführen. |

Sicherheits- und Fehlertests erfolgen in autorisierten isolierten Laborumgebungen mit synthetischen Daten statt Produktionscredentials oder -systemen. Ergebnisse nennen Revision, Konfiguration, Umgebung, erwartetes und beobachtetes Verhalten, Nachweise, Grenzen und Reproduktionsanleitung. Ungetestete Fähigkeiten bleiben ausdrücklich unbestätigt.

Für den Erstauftrag fokussierte Build/Reuse-Entscheidung zu unmittelbar relevanten Lücken mit Nachweisen/Lizenzhinweisen erfassen. Keine erschöpfenden Tests aller Kandidaten vor Implementierung verlangen; weitere Forschung nach Bedarf. Reales Produkt statt eigenständigem Wegwerf-Mock entwickeln.

## 17. Roadmap und erster praktischer Meilenstein

Die bestätigte Zweistufenroadmap steht in [ROADMAP.de.md](ROADMAP.de.md).

| Stufe | Meilenstein | Ergebnis |
| --- | --- | --- |
| 1 | A – Fokussierte Forschung | Kleinste passende Lösung und Schnittstelle; gezielte Lückenanalyse |
| 1 | M01+M02 – Realer Vertikalschnitt | Generische Prozesssteuerung, echter Codex, dauerhafte Absicht/Ergebnis, geschützte Checks und sichere Installation/Entfernung |
| 1 | Erste UFC-Nutzung | Begrenzter genehmigter UFC-Auftrag nach einschlägigen Sicherheits-/Abnahmetoren |
| 1 | M03–M09 | Queue/Recovery/Quota, lokale und entfernte Checks; fake-time-Zieltests ohne UFC-Verzögerung |
| 2 | Bedarfsorientierter Ausbau | Weitere Agenten, Workflows, Plattformen und Integrationen |

Test-Doubles nur Fixtures; kein eigenständiger Mock-Meilenstein. Frühe Praxisnutzung ist keine vollständige Stufe-1-Abnahme. Kein GUI, Cluster, komplexer Workflowgraph oder automatische Veröffentlichung erforderlich. Siehe [Lastenheft Stufe 1](docs/requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md).

## 18. Dokumentation und Projektsteuerung

Englisch ist die vorgesehene Hauptsprache; vollständige deutsche Begleitdokumente nutzen die Endung .de.md. Die [Dokumentationsübersicht](docs/README.de.md) führt zu den anfänglichen Entwürfen. Diese sind Forschungsgrundlagen, keine Implementierungs- oder Ratifikationsnachweise.

Dokumentationsbereiche umfassen Strategie und Charter, Anforderungen, Architekturentscheidungen, Bedrohungsmodell, Sicherheit, Governance, Agentenschnittstellen, Zustandsmaschine, Checkpoints und Recovery, Verifikationsstrategie, Evaluierung und Roadmap.

Entscheidungen dokumentieren Kontext, Alternativen, Begründung, Nachweise, Status und Folgen. Vorgeschlagene von genehmigten Anforderungen sowie implementiertes von geprüftem und abgenommenem Verhalten unterscheiden.

Das Repository dient zunächst der öffentlichen Forschung und Dokumentation von Entscheidungen. Private Chatarchive, Credentials, vertrauliche Betriebsdaten und persönliche Projektunterlagen gehören nicht in öffentliche Versionsverwaltung.

Änderungen sollen verhältnismäßig, überprüfbar und nachvollziehbar sein. [AGENTS.md](AGENTS.de.md) enthält projektspezifische Regeln für automatisierte Mitwirkende. Diese README autorisiert keine autonome Implementierung, Release-Veröffentlichung oder sicherheitskritische Aktion.

## 19. Mitwirkung

Nächster Schritt ist begrenzte Implementierung mit fokussierter Forschung und genehmigten Aufträgen; siehe Implementierungsbriefing.

Vor dem Vorschlag neuer Komponenten erläutern, welche Anforderung erfüllt werden soll, ob vorhandene Werkzeuge genügen, welche Nachweise die Entscheidung stützen und welcher Wartungsaufwand entsteht.

Issues und Pull Requests unterscheiden Fakten, Hypothesen und vorgeschlagene Entwürfe. Keine privaten Daten, Credentials, sensiblen Prompts oder ausnutzbaren Details realer Systeme veröffentlichen. Sicherheitsprobleme verantwortungsvoll behandeln; vor operativem Einsatz wird ein Offenlegungsprozess eingerichtet.

Es existiert noch keine Installations- oder Schnellstartanleitung, da keine lauffähige Implementierung bereitsteht. Ein Clone liefert Dokumentation, das erste Persistenzmodul und Entwicklertests.

## 20. Lizenz

Das Repository steht unter der [MIT-Lizenz](LICENSE). Fremdsoftware, Dokumentation und wiederverwendete Materialien unterliegen ihren jeweiligen Lizenzen und Hinweisen. Integration setzt eine geeignete Lizenz- und Herkunftsprüfung voraus.

---

**SASD Autonomous Software Engineering Infrastructure (ASEI)**

*Kontrollierte Autonomie. Persistente Entwicklung. Unabhängige Nachweise. Menschliche Verantwortung.*


### Betrieb und architektonische Fortführung
[Entwicklungsumgebungen](docs/architecture/DEVELOPMENT-ENVIRONMENTS.de.md) · [Installationslebenszyklus](docs/operations/INSTALLATION-LIFECYCLE.de.md) · [Agentenvertrag](docs/components/sdm/AGENT-INTERFACE.de.md). Anbieterunabhängiger Kern ist Architekturvorgabe; reale Portabilität erst nach zweitem Adapter. UFC-Erstnutzung, später fake-time remote. Die [fünf strategischen Leitmotive](docs/strategy/ENGINEERING-PHILOSOPHY.de.md#fünf-strategische-leitmotive-bestätigt-17122026) leiten jede Iteration.
