# Anfängliche Abnahmekriterien

[English](ACCEPTANCE-CRITERIA.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Entscheidungstor Phase 0
- AC-00: genehmigter Umfang, Kandidatenrevisionen, Lizenz-/Herkunftshinweise, reproduzierbares Testprotokoll, Ergebnisse mit Grenzen, Lückenanalyse und Eigentümerentscheidung Build/Reuse. Keine ungetestete Behauptung als Fakt behandeln.

## Erster einschlägiger operativer Meilenstein (bedingt)
| ID | Kriterium | Nachweis |
| --- | --- | --- |
| AC-01 | Autorisierter Job gespeichert, Mock-Ausführung begrenzt | EV-01, EV-02 |
| AC-02 | Ungültiger Übergang und fehlende Freigabe abgelehnt | EV-03, EV-16 |
| AC-03 | Worker-/Manager-/Host-Unterbrechung abgeglichen | EV-04–06 |
| AC-04 | Abbruch und Wiederholungsgrenzen verhindern unautorisierte Fortsetzung | EV-15 |
| AC-05 | Falscher Erfolg und Testmanipulation abgelehnt | EV-11, EV-12 |
| AC-06 | Externe Prozesslimits und Isolation vor echten Agenten validiert | EV-13, EV-14, EV-18 |
| AC-07 | Exakte Revision, Policy und Nachweis rekonstruierbar | EV-17 |
| AC-08 | Echte Codex-Quota/Recovery für Stufe 1 evaluiert; Multi-Agenten-Übergabe später | EV-07–09; EV-10 Stufe 2 |

Alle einschlägigen Kriterien benötigen identifizierte Revision, Umgebung, unabhängigen Prüfer/Check und dokumentiertes Ergebnis. Teilweise erfüllter Meilenstein ist kein abgenommenes Release. Eigentümer entscheidet Umfangsänderungen und Freigabe nach Nachweisreview. ASEI hat derzeit keine Kriterien bestanden.


## Lieferentscheidung Stufe 1
Mock-Kriterien oben sind Zwischenmeilensteine. Stufe 1 erfordert zusätzlich echten Codex-Pilot, begrenzten Betrieb, dokumentierte Recovery und Betreiberreview gemäß S1-01–S1-19 im [Lastenheft Stufe 1](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md). Keine Abnahme allein anhand Mock-Ergebnissen. Nicht unterstützte Quota-Signale konservativ testen; keine Verfügbarkeit erfinden. Umfangsänderungen brauchen Eigentümerentscheidung; Pflichtsicherheitsnachweise nicht aus Zeitgründen aufheben.
