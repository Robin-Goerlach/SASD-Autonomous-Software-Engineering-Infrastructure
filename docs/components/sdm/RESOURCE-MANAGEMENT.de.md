# Ressourcen- und Quota-Management

[English](RESOURCE-MANAGEMENT.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Ressourcendimensionen
Lokale CPU-/RAM-/Speicher-/Prozess-/Laufzeitgrenzen, Anbieter-Request-/Tokenrate, Abonnementquota, Geldbudget, Parallelität und Energie-/Betriebsaufwand unterscheiden. Umfang (Job/Projekt/Anbieter), Einheit, Grenze, beobachteten Verbrauch, Quelle, Zeitpunkt, Unsicherheit und nächsten zulässigen Zeitpunkt falls bekannt erfassen. Unbekannt heißt weder unbegrenzt noch null.

| Ereignis | Policy-Aktion |
| --- | --- |
| Lokales Limit | Executor drosselt/beendet gemäß Policy; sicheren Checkpoint möglichst erhalten |
| Rate Limit | Anbietervorgaben beachten; begrenztes Backoff und Versuche |
| Abonnement erschöpft | Pausieren/blockieren; keine Prüf-Schleife oder Umgehung; Fortsetzung nach unterstütztem Verfügbarkeitssignal und Befugnisprüfung |
| Geldbudget | Neue kostenpflichtige Arbeit stoppen; reservierten/laufenden und verspätet gemeldeten Verbrauch beachten |
| Authentifizierungsfehler | Blockieren und Eigentümereingriff anfordern |
| Unbekannter kritischer Verbrauch | Wo erforderlich fail-closed; sonst explizite konservative Policy |
| Retry-Grenze | Blockieren/eskalieren statt Schleife |

Vor Scheduling autorisierte Menge reservieren; beobachteten Verbrauch verrechnen und ungenutzte Reservierung nach Abgleich freigeben. Keine harte Kostendurchsetzung behaupten, wenn Anbietermeldungen verzögert sind. Lokale Limits extern nachweisbar durchsetzen. Anbieter nicht allein zur Kontingentumgehung wechseln; Übergabe benötigt autorisierten kompatiblen Anbieter und Datenpolicy.

## Forschung
Unterstützte Codex-Quota- und Ereignisschnittstellen untersuchen; Abonnement und API unterscheiden. Erschöpfung mit gezielten Fixtures neben realer Integration simulieren; tatsächliche Anbietersignale separat prüfen. Leerlauf- und Aktivverbrauch unter Linux messen; Schwellen nach Nachweisen festlegen. Keine Vorhersage von Quota-Reset, Kosten oder Anbietergarantie behauptet.


## Adaptergrenze und frühe Nutzung
Generische lokale Limits durch Executor; anbieterspezifische Verbrauchs-/Zulässigkeitsbeobachtung aus Adaptern mit Einheiten, Aktualität, Umfang und Nachweis. Keine global gleichartige Quota voraussetzen. Fehlende/nicht unterstützte Fähigkeit erfassen; bei Unklarheit konservativ blockieren/manuell fortsetzen. Erste begrenzte echte UFC-Nutzung: fehlende automatische Quotabehandlung erlaubt keine Retries; stoppen/berichten, keine neuen kostenpflichtigen Aufrufe ohne Freigabe. Budgets/Betriebsaufwand anhand realer Erfahrung festlegen.
