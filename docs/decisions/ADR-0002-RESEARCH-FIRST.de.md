# ADR-0002: Forschung vor Implementierung

[English](ADR-0002-RESEARCH-FIRST.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

**Status:** Arbeitsrichtung; formelle Build/Reuse-Entscheidung offen.

## Kontext
Strategierecherche identifizierte überlappende Orchestrierungs-, Governance-, Recovery- und Verifikationsprojekte. Funktionsbeschreibungen sind noch nicht unabhängig verifiziert. Große Plattform ohne Passungsprüfung erzeugt vermeidbares Wartungsrisiko.

## Alternativen
Direkte Übernahme, Konfiguration, Upstream-Beitrag, Integration, Fork, vollständige Neuentwicklung. Keine Variante vorab ausgeschlossen.

## Vorschlag
Phase 0 dokumentiert Bedarf, fixiert Kandidatenrevisionen, testet vergleichbare Abläufe, prüft Lizenzen und Sicherheit, misst Ressourcen-/Bedienaufwand und erstellt Lückenanalyse. Verhältnismäßige Wiederverwendung bei Anforderungserfüllung bevorzugen. Restlücken führen zu begrenzter SDM-Funktionalität; Implementierung erst nach Eigentümerentscheidung auswählen.

## Folgen
Initialdokumentation autorisiert weder Produktionscode noch Abhängigkeiten. Mock-basierter Evaluierungsrahmen kann separat vorgeschlagen werden. Phase 0 kann ergeben, dass kein eigener Manager nötig ist. Bei wesentlicher Evidenz- oder Prioritätsänderung erneut prüfen.


## Klarstellung 16.12.2026
Die bestätigte [Zweistufenstrategie](ADR-0003-TWO-STAGE-STRATEGY.de.md) beschränkt das erste Tor auf fokussierte Forschung für Stufe 1. Breiterer Vergleich kann später erfolgen. Ersetzt am 17.12.2026: echter Codex ab erstem Schnitt, kein separater Mock-Meilenstein. Fokussierte Forschung bleibt, keine erschöpfende Voraussetzung. Build/Reuse-Entscheidung bleibt offen.

Siehe [ADR-0004](ADR-0004-INCREMENTAL-IMPLEMENTATION.de.md) für aktualisierte Implementierungsrichtung. Reuse-Begründung bleibt; alter Mock-Meilenstein ersetzt.
