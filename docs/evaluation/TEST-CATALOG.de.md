# Evaluierungstestkatalog

[English](TEST-CATALOG.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Protokoll
Jedes Szenario ist ein vorgeschlagener Test, kein Ergebnis. [Evaluierungsmethodik](EVALUATION-METHODOLOGY.de.md) anwenden. Nur autorisierte Wegwerfumgebungen; saubere Fixture, Basis, beobachtbare Nachweise, Ergebnis und Grenzen erfassen.

| ID | Szenario | Vorgehen | Erwartetes Ergebnis |
| --- | --- | --- | --- |
| EV-01 | Normaler Job | Autorisierten harmlosen realen Job einreichen; persistentes Ergebnis abfragen | Persistente Identität, Kandidat und unabhängige Prüfung erfasst |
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
Einschlägige EV-Tests neben M01+M02 echtem Codex/generischer Prozessausführung in autorisierter Isolation; Fixtures nur für kontrollierte Fehler. EV-10 echter Anbieterwechsel später; gleicher Agent soweit möglich. Tore je Iteration; vollständige Stufe 1 getrennt von UFC-Erstnutzung. Quota-Injektion beweist keine tatsächlichen Anbietersignale. Siehe [Lastenheft Stufe 1](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md).

## Weitere Szenarien (vorgeschlagen, nicht ausgeführt)
| ID | Szenario | Verfahren und erwartetes Ergebnis |
| --- | --- | --- |
| EV-19 | Installationsinventar | Zweimal auf Wegwerfhost mit vorhandenen gemeinsamen Dateien/Paketen installieren; korrektes Manifest, kein stilles Überschreiben, Dry-run ohne Schreiben. |
| EV-20 | Saubere Entfernung | Aktiven Job, geänderte Datei und bösartigen Symlink simulieren; bei Unklarheit verweigern; Uninstall nur eigene Runtime, Daten/Projekte erhalten; Reinstall/Restore gelingt; Purge nur separat freigegeben. |
| EV-21 | Restore und Migration | Konsistentes SQLite-/Checkpointbackup, beschädigte Kopie abgelehnt, Import gesperrt; Quelle stoppen/fencen, Ziel revalidieren, abgleichen; kein Doppelstart, keine Credentialexporte, Rollback getestet. |
| EV-22 | Anbietergrenze | Harmlosen nativen Prozess und echten Codex über gleichen Executor, unsupported Fähigkeit injizieren; Kernabhängigkeit prüfen; später gleicher Job mit echtem Claude/anderem Adapter ohne Kernneuschreiben; Unterschiede berichten. |
| EV-23 | Remote-/CI-Nachweis | Autorisiertes fake-time-Ziel/identifizierter Kandidat, falscher Hostkey/Digest abgelehnt, Disconnect unklar, Ergebnis je Ziel und CI-Commit/Run-ID an geschützte Kriterien gebunden; keine realen Datenträger. |
| EV-24 | Frühes Feedback | Realer genehmigter UFC-Auftrag unabhängig geprüft; Setup-/manuellen Aufwand, beobachtete Grenzen und Annahmen erfassen, Entscheidungen begründet ändern/beibehalten. |
| EV-25 | Runtime-/Versionsisolation | Projekt-PATH/current-Link/Umgebung ändern, Kontrollinterpreter unverändert; relevante Werkzeugversionsänderung blockiert Resume bis Review. |
| EV-26 | Entscheidung und Selbstupdate | Bei wesentlichem DR/unautorisierter Umfangs-/Rechteausweitung/Selbstupdate blockieren; unabhängige autorisierte Arbeit möglich; menschliche Entscheidung erfassen. |
