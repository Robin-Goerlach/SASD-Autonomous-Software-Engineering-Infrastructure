# Evaluierungsmethodik

[English](EVALUATION-METHODOLOGY.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Versuchsaufbau
Wegwerf-Linux-VM mit synthetischem Repository, kleiner deterministischer Aufgabe (z.B. reine Funktion aus festen Anforderungen), geschützten Abnahmetests und Mock-Adapter soweit unterstützt vorbereiten. Kandidatencommit, OS-/Werkzeugversionen, Konfiguration, Policy, Fixture-Commit und Katalogrevision fixieren. Ungeprüfte Kandidaten nicht auf Produktivhosts installieren, keine echten Geheimnisse.

Gleiche Szenarien je Kandidat; nicht unterstützte Fähigkeiten und Abweichungen dokumentieren. Normale Basis herstellen, je einen Fehler einbringen, Job-/Worker-/Artefaktzustand beobachten, Policy erneut prüfen, redigierte Nachweise erfassen und saubere Umgebung wiederherstellen. Fehler soweit möglich wiederholen, um reproduzierbares Verhalten von Zufall zu unterscheiden.

## Nachweisstufen
E0 unbekannt; E1 Dokumentationsbehauptung; E2 Codebefund; E3 reproduziertes kontrolliertes Experiment; E4 unabhängig wiederholtes Experiment. Status getrennt erfassen: bestanden, teilweise, fehlgeschlagen, unbekannt, nicht anwendbar. E1-Behauptung ist kein E3-Bestehen.

Pflichtkriterien sind Entscheidungstore. Erst danach weitere Faktoren bewerten: Wartbarkeit, Installations-/Bedienaufwand, Ressourcen, Portabilität, Schnittstellenstabilität, Lizenzen und Kosten. Laufzeit, Betreibereingriffe, CPU/RAM/Speicher und Anbieternutzung soweit beobachtbar messen; Einheiten und Unsicherheit erfassen.

## Ergebnisdatensatz
Kandidat/Version, Datum, Prüfer, Umgebung, Test-ID, Voraussetzungen, Schritte, erwartetes/beobachtetes Ergebnis, Artefaktprüfsumme und Logreferenz, Status/Nachweisstufe, Grenzen, Wiederholbarkeit, Bereinigung und Reviewer. Ausgaben vor Veröffentlichung redigieren. Siehe [Katalog](TEST-CATALOG.de.md) und [Ergebnisübersicht](results/README.de.md).


## Iterative Nutzung als Evidenz
Fokussierter Kandidatenvergleich keine erschöpfende Voraussetzung. Harmlose reale Befehle und echten Codex ab erstem Schnitt testen; Fixtures nur deterministische Fehlerinjektion. UFC als realer Pilot nach einschlägigen Toren, tatsächlichen Arbeits-/Betriebsaufwand gegenüber bisherigem manuellen Ablauf messen. Hypothesen, Gegenevidenz, Entscheidungen und Folgearbeiten erfassen; fake-time remote später. E3/E4-Nachweise für zweiten echten Adapter nötig für Portabilitätsbehauptung. Lebenszyklustests inkl. Uninstall/Migration; genaue Umgebungen/Artefakte fixieren. Siehe [Implementierungsbriefing](../strategy/IMPLEMENTATION-BRIEF.de.md).
