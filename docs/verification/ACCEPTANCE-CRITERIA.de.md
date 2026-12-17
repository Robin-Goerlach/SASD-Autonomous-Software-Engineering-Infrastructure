# Anfängliche Abnahmekriterien

[English](ACCEPTANCE-CRITERIA.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Entscheidungstor Phase 0
- AC-00: genehmigter Umfang, Kandidatenrevisionen, Lizenz-/Herkunftshinweise, reproduzierbares Testprotokoll, Ergebnisse mit Grenzen, Lückenanalyse und Eigentümerentscheidung Build/Reuse. Keine ungetestete Behauptung als Fakt behandeln.

## Erster einschlägiger operativer Meilenstein (bedingt)
| ID | Kriterium | Nachweis |
| --- | --- | --- |
| AC-01 | Autorisierter Job gespeichert, reale Ausführung begrenzt | EV-01, EV-02 |
| AC-02 | Ungültiger Übergang und fehlende Freigabe abgelehnt | EV-03, EV-16 |
| AC-03 | Worker-/Manager-/Host-Unterbrechung abgeglichen | EV-04–06 |
| AC-04 | Abbruch und Wiederholungsgrenzen verhindern unautorisierte Fortsetzung | EV-15 |
| AC-05 | Falscher Erfolg und Testmanipulation abgelehnt | EV-11, EV-12 |
| AC-06 | Externe Prozesslimits und Isolation vor echten Agenten validiert | EV-13, EV-14, EV-18 |
| AC-07 | Exakte Revision, Policy und Nachweis rekonstruierbar | EV-17 |
| AC-08 | Echte Codex-Quota/Recovery für Stufe 1 evaluiert; Multi-Agenten-Übergabe später | EV-07–09; EV-10 Stufe 2 |

Alle einschlägigen Kriterien benötigen identifizierte Revision, Umgebung, unabhängigen Prüfer/Check und dokumentiertes Ergebnis. Teilweise erfüllter Meilenstein ist kein abgenommenes Release. Eigentümer entscheidet Umfangsänderungen und Freigabe nach Nachweisreview. ASEI hat derzeit keine Kriterien bestanden.


## Lieferentscheidung Stufe 1
AC-01–08 gelten für vollständigen Stufe-1-Umfang; gezielte Test-Doubles nur Fixtures. Erste sichere UFC-Nutzung hat separates begrenztes Tor unten. Kein automatisches Quota-Resume vor Unterstützung/Nachweis. Einschlägige Pflichtsicherheitskontrollen nicht aufheben. Siehe [Lastenheft Stufe 1](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md).

## Erstnutzungstor und zusätzliche Kriterien
- AC-09 (M01+M02 / UFC): Eigentümerfreigabe Auftrag und fokussierte DRs; echter harmloser Codex und normaler Prozess über gemeinsamen Executor; dauerhafte Absicht/Versuch und beobachtetes Ergebnis, begrenzter Prozessbaum, tatsächliche Isolation und geschützter unabhängiger Check; keine ungeprüfte unbeaufsichtigte Recovery, keine realen Datenträger. Install/Uninstall und Betriebsgrenzen dokumentieren. Menschliches Review vor Kandidatenabnahme. Spätere zurückgestellte Anforderungen erfassen; einschlägige fehlgeschlagene Kontrolle blockiert Nutzung.
- AC-10 (S1-22/23): Inventar/sichere Entfernung, Reinstall mit Erhalt gemeinsamer Daten; konsistenter Restore/exklusiver Cutover vor Migrationsbehauptung nachweisen (EV-19–21).
- AC-11 (S1-20): generischer Kernvertrag mit echtem Codex geprüft; Anbieterportabilität erst nach zweitem echtem Adapter abnehmen (EV-22); fehlende Fähigkeiten explizit.
- AC-12 (S1-25): authentifiziertes Testziel und digestgebundene unabhängige Ergebnisse; Remote-/CI-Nachweise vor Remotesupportbehauptung (EV-23).
- AC-13 (S1-26): reales UFC-Feedback mit unabhängig geprüftem Kandidaten und gemessenem Aufwand, dokumentierte Änderungen oder beibehaltene Annahmen (EV-24).
- AC-14 (S1-21/24): expliziter Kontrollinterpreter/Projektumgebung, Drift-/blockierende DR-Tests (EV-25/26).
Vollständige Stufe-1-Abnahme umfasst S1-01–26 mit Einschlägigkeit und explizit eigentümergenehmigten Rückstellungen. Frühe begrenzte Nutzung zertifiziert nicht gesamte Stufe 1. Siehe [Implementierungsbriefing](../strategy/IMPLEMENTATION-BRIEF.de.md).
