# Checkpoint- und Recovery-Modell

[English](CHECKPOINT-RECOVERY.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Manifest
Checkpoint umfasst Job-/Spezifikationsrevision, Versuch, Projekt-/Adapteridentität; Git-Basis- und Kandidatenrevision; Prüfsumme ausdrücklich erfasster uncommitteter Änderungen/Artefakte; Arbeitsbereichs-/Umgebungsidentität; Anforderungs-, Architektur-, Kriterien-/Policyverweise; erledigte/offene Arbeit und Entscheidungen; Prüfbeobachtungen; Verbrauch; Befugnis und Recovery-Anweisungen. Git-Commit allein genügt nicht. Keine Credentials oder verborgenen Modellgedanken.

## Persistenzprotokoll
Staging-Manifest und referenzierte Artefakte schreiben, Vollständigkeit und Integrität validieren, dann atomar Vollständigkeitsmarke veröffentlichen und letzten gültigen Zeiger aktualisieren. Bei Fehler letzten gültigen Checkpoint erhalten. Genaue Transaktions-/fsync-/Backupstrategie hängt von Speicherwahl ab. Restore durch Fehlertests prüfen, nicht nur erfolgreiche Schreibvorgänge.

## Abgleichalgorithmus
1. Zuteilung für unklaren Job einfrieren; letzte dauerhafte Spezifikation, Versuche und Checkpoint laden.
2. Tatsächliche Workeridentität, Arbeitsbereichsrevision, Artefaktintegrität und externe Nebenwirkungen beobachten.
3. Erledigte, unvollständige und unklare Effekte erkennen; Doppelausführung vermeiden.
4. Autorisierung, Policy, Limits, Abhängigkeiten und Adapterkompatibilität erneut prüfen.
5. Sichere Fortsetzung, begrenzten Retry mit neuem Versuch, Rekonstruktion, Quarantäne oder Eskalation wählen. Widerrufene/abgebrochene Arbeit niemals fortsetzen.
6. Begründung und Ergebnis erfassen; betroffenen Kandidaten neu prüfen.

Absturz, Host-Neustart, Netz, Rate, Quota, Kosten, Rechte, ungültiges Ergebnis und Speicherkorruption unterscheiden. Unklare Nebenwirkungen benötigen Betreiberentscheidung. Agentenübergabe braucht kompatible Artefakte, genehmigten Datentransfer und unabhängige Validierung. Recovery ist explizite Operation, kein generischer Retry.


## Migration und Umgebungskontinuität
SQLite gewählt: konsistentes Backup und Checkpoint-/Artefaktkonsistenz entwerfen, keine Live-DB-Kopie. Aufgelöste Werkzeug-/Umgebungsversionen und Versuchsadapter erfassen, Anbietersitzung getrennt; nach PATH/current-Wechsel, Hostumzug oder Adapterwechsel revalidieren. Unbekannte Sitzungskontinuität nicht behaupten. Importierte Queue bleibt gesperrt bis alter Besitzer gestoppt/gefenced, Artefakte geprüft, Identitäten zugeordnet, Anbieter neu authentifiziert, Befugnisse/externe Effekte abgeglichen. Siehe [Installationslebenszyklus](../../operations/INSTALLATION-LIFECYCLE.de.md). Erste begrenzte reale Nutzung ggf. mit explizitem manuellem Abgleich bei ungeprüfter automatischer Recovery; nie still neu starten oder volle Recovery behaupten.
