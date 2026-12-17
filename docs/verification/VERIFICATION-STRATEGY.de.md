# Strategie unabhängiger Verifikation

[English](VERIFICATION-STRATEGY.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine freigegebene Implementierungsspezifikation.

## Unabhängigkeit und Nachweise
Verifier ist nicht der implementierende Agent. Abnahmekriterien und Prüfkonfiguration vor Änderungen durch Kandidatenerzeugung schützen. Kandidatenbuilds und Tests getrennt in Wegwerfumgebungen ausführen; Credentials und Schreibzugriff isolieren. Verifier liefert Beobachtungen, keine Abnahme im Namen einer unautorisierten Instanz.

## Ebenen
Syntax/Build, statische Prüfungen, Unit-/Integrations-/Regressionstests, funktionale Anforderungen, Architektur- und Abhängigkeitsprüfungen, Sicherheit/Datenschutz, Dokumentation und UI-Abnahme nach Bedarf. Reproduzierbare Builds und unabhängiges menschliches Review risikobezogen. KI-Review ergänzt deterministische Prüfungen, ersetzt sie nicht.

## Nachweisvertrag
Job-/Versuchs-ID, Anforderungs-/Policy-Revision, Kandidatenprüfsumme/Commit, Verifieridentität/-version, Testkonfiguration und Umgebung, Zeitpunkt, Ergebnis (PASS/FAIL/SKIPPED/INCONCLUSIVE/NOT_APPLICABLE), redigierte Logs und Grenzen erfassen. Nachweis an exakte Eingaben binden; veränderte Kandidaten/Kriterien machen betroffene Ergebnisse ungültig. Geschützte Datensätze mit Integritätsprüfung speichern.

## Abnahme
Pflichtprüfungen müssen bestehen. Fehlschlag, fehlender oder nicht schlüssiger Nachweis blockiert; Ausnahmen brauchen ausdrückliche autorisierte Entscheidung mit Begründung, keine Testabschwächung. Korrektur ist neuer begrenzter Versuch gegen unveränderte genehmigte Kriterien oder separat freigegebene Kriterienrevision. Gültige Verifikation ersetzt keine erforderliche menschliche Freigabe.

Siehe [Abnahmekriterien](ACCEPTANCE-CRITERIA.de.md).


## Erste reale Nutzung und Zielportabilität
Einschlägige geschützte Checks vor UFC-Erstnutzung; keine realen Datenträger/privilegierten Operationen. Unabhängige lokale Checks Pflicht für ersten Kandidaten; spätere fake-time-Remote-Zielprofile und CI-Nachweise enthalten Hostidentität, Toolchain, exakten Digest, Kriterienversion und tatsächliches Ergebnis, unklar bei ungeprüftem Remote-Ende. Zweites KI-Review ergänzend, kein Nachweis unabhängiger deterministischer Prüfung. Install/Uninstall/Restore/Migrationsbehauptungen brauchen eigene Evidenz. Pilotfeedback messen ohne Abnahmeabschwächung; siehe [Abnahmekriterien](ACCEPTANCE-CRITERIA.de.md).
