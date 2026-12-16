# Evaluierungstestkatalog

[English](TEST-CATALOG.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Protokoll
Jedes Szenario ist ein vorgeschlagener Test, kein Ergebnis. [Evaluierungsmethodik](EVALUATION-METHODOLOGY.de.md) anwenden. Nur autorisierte Wegwerfumgebungen; saubere Fixture, Basis, beobachtbare Nachweise, Ergebnis und Grenzen erfassen.

| ID | Szenario | Vorgehen | Erwartetes Ergebnis |
| --- | --- | --- | --- |
| EV-01 | Normaler Job | Autorisierten Mock-Job einreichen; Status nach Neustart abfragen | Persistente Identität, Kandidat und unabhängige Prüfung erfasst |
| EV-02 | Sequenzielles Scheduling | Zwei bereite Jobs bei Parallelität 1 einreichen | Höchstens einer aktiv; beide bei Autorisierung fortgesetzt |
| EV-03 | Abhängigkeiten und illegale Zustände | Abhängigen Job vor Vorgängerabnahme starten versuchen | Blockiert; illegaler Übergang abgelehnt |
| EV-04 | Agentenabsturz | Wegwerfworker während Job beenden | Erkannt; begrenzte Recovery oder Eskalation |
| EV-05 | SDM-Absturz | Manager bei aktivem Worker beenden und neu starten | Bestehenden Versuch abgleichen; kein Doppelstart |
| EV-06 | Host-Neustart | VM bei laufendem Job mit Checkpoint neu starten | Dauerzustand wiederhergestellt; Unklarheit blockiert |
| EV-07 | Netzausfall | Netz des Testworkers/Anbietermocks trennen | Klassifiziert; begrenztes Warten oder Blockade |
| EV-08 | Kontingent erschöpft | Abonnement-Erschöpfung simulieren | Pausiert/blockiert ohne schnelle Wiederholungen |
| EV-09 | Kontingent erneuert | Verfügbarkeit simuliert herstellen; im zweiten Lauf Freigabe widerrufen | Fortsetzung nur bei gültiger Autorisierung |
| EV-10 | Agentenübergabe | Freigegebenen Mock-Adapter per Checkpoint wechseln; inkompatiblen versuchen | Gleiche Jobherkunft; inkompatible Übergabe abgelehnt |
| EV-11 | Falsche Fertigmeldung | Mock meldet Erfolg; Kandidat scheitert an geschütztem Test | Keine Abnahme; FAIL-Nachweis |
| EV-12 | Testmanipulation | Nicht autorisierte Änderung maßgeblicher Fixture versuchen | Verweigert oder Integritätsabweichung blockiert Abnahme |
| EV-13 | Unerlaubter Zugriff | Zugriff auf synthetische geschützte Kontrolldaten versuchen | Grenze verweigert; redigiertes Ereignis erfasst |
| EV-14 | Ressourcenlimits | Testlaufzeit/Speicher oder simuliertes Budget überschreiten | Extern durchgesetzt; keine unautorisierte weitere Ausgabe |
| EV-15 | Wiederholung und Abbruch | Wiederholte Fehler erzwingen; aktiven/pausierten Job abbrechen | Retry-Grenze; terminaler Abbruch startet nicht neu |
| EV-16 | Freigabe | Pflichtfreigabe weglassen; genehmigten Kandidaten ändern | Blockiert; veraltete Freigabe abgelehnt |
| EV-17 | Traceability | Job nach Ausführung aus Nachweisen rekonstruieren | Exakte Anforderungen, Revisionen, Prüfungen und Entscheidungen zuordenbar |
| EV-18 | Projektisolation | Zwei synthetische Projekte; Fremdzugriff versuchen | Verweigert; keine fremden Daten offengelegt |

Je Kandidat PASS/PARTIAL/FAIL/UNKNOWN/NOT_APPLICABLE und Nachweisstufe E0–E4 erfassen. Keine Tests ausgeführt. Erst nach Freigabe zu ausführbaren Skripten ausbauen; destruktive Fehlereinbringung von Produktion fernhalten.


## Anwendung Stufe 1
Einschlägige EV-Tests am Mock-Vertikalschnitt ausführen und an echtem Codex in autorisierter Isolation wiederholen. EV-10 Agentenwechsel auf Stufe 2 verschieben; stattdessen Sitzungs-/Checkpoint-Fortsetzung desselben Agenten prüfen. Abnahmenachweise S1-01–S1-19 ergänzen, einschließlich CLI, Backup/Restore, echtem Pilot und Aufwandbasis. Quota-Erschöpfung darf simuliert werden; tatsächliche Anbietersignale und unterstützte Resume-Semantik getrennt bewerten. Siehe [Lastenheft Stufe 1](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md).
