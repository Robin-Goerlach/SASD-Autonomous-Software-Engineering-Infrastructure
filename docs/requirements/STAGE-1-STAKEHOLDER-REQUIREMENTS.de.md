# Lastenheft Stufe 1 — praktisch nutzbarer SDM

[English](STAGE-1-STAKEHOLDER-REQUIREMENTS.md)

> Basis 16.12.2026. Zweistufenstrategie und Name SDM vom Eigentümer bestätigt; einzelne Anforderungen nachfolgend zur Prüfung vorgeschlagen, keine Implementierungsfreigabe.

## 1. Zweck und Herkunft

ASEI soll unsere Entwicklungskapazität vervielfachen, nicht selbst zu ihrem größten Verbraucher werden. Stufe 1 soll einem Einzelentwickler ein kleines praktisches Linux-Werkzeug bieten, um echte Codex-gestützte Arbeit ohne Dauerüberwachung und manuelle Neustarts nach jeder Kontingentunterbrechung fortzusetzen. Stufe 2 erweitert die Infrastruktur erst nach Erfahrungen. Dieses Lastenheft konkretisiert das [Gesamtlastenheft](STAKEHOLDER-REQUIREMENTS.de.md), ersetzt aber nicht die langfristigen Ziele.

Die ursprüngliche Diskussion beschrieb deterministischen Linux-Dienst, persistente Queue, Prozessüberwachung, Quota-bewusstes Pausieren/Fortsetzen, Sitzungsreferenzen, Checkpoints, unabhängige Tests und CLI. Das hochgeladene Filesystem-Converter-Archiv stützt unabhängige Verifikation und Wiederherstellung als allgemeine Entwicklungsprinzipien, enthält aber nicht die vollständige ursprüngliche SDM-Diskussion. Anforderungen leiten sich aus wiedergefundenen früheren Überlegungen und der heutigen Zweistufenentscheidung des Eigentümers ab; operative Details sind neue Vorschläge.

## 2. Beabsichtigter Ablauf

Eigentümer registriert ein Projekt, wählt ein kleines Arbeitspaket, definiert dessen Abnahmeprüfungen und autorisiert Ausführung. SDM speichert dauerhaft und startet Codex im begrenzten Arbeitsbereich. Der Eigentümer kann das Terminal schließen. Bei erschöpfter Quota sichert SDM Fortschritt, markiert Ursache, wartet auf unterstütztes Zulässigkeitssignal oder Bedienerentscheidung und setzt sicher fort. Nach Implementierung führt SDM genehmigte unabhängige Prüfungen aus, erzeugt Bericht und überlässt Merge/Release dem Eigentümer.

## 3. Grenzen

Ein lokaler Linux-Kontrollhost; Codex einziger erforderlicher echter Agent; standardmäßig ein aktiver Job; lokale CLI; sequenzielle Jobs in ausdrücklich registrierten Projekten. Mock ist für Entwicklung und Fehlertests nötig, aber keine nutzbare Stufe-1-Lieferung. GUI, verteilter Cluster, autonome Anforderungszerlegung, komplexe DAG Engine, anbieterübergreifende Übergabe, automatische Merges/Releases, Windows-/macOS-Laufzeit, PIMS-Integration und eigenes Sprachmodell sind nicht erforderlich. Kernsicherheit, Recovery und unabhängige Verifikation nicht auf Stufe 2 verschieben.

## 4. Funktionale und betriebliche Anforderungen

Alle S1-IDs sind als Pflichtanforderungen für einen Stufe-1-Pilot vorgeschlagen, sofern der Eigentümer den Umfang nicht ausdrücklich begründet ändert. ST-Verweise beziehen sich auf das Gesamtlastenheft. Nachweise sind Abnahmeentwürfe, keine Ergebnisse.

| ID | Bezug | Anforderung | Abnahmenachweis |
| --- | --- | --- | --- |
| S1-01 | ST-01, ST-13 | Ein ausdrücklich freigegebenes lokales Git-Projekt registrieren und einen begrenzten Job mit Ziel, Prompt/Anforderungsreferenz, Basisrevision, erlaubtem Umfang und Abnahmeprüfungen einreichen. Keine autonome Planung. | Gültigen Job annehmen; fehlendes Projekt, Kriterien oder Befugnisse ablehnen. |
| S1-02 | ST-01, ST-02 | Queue, Jobspezifikation und jeden Versuch vor Ausführung persistent speichern; unabhängig von Terminal und Anmeldung. | CLI schließen und Dienst neu starten; Queue und Identitäten bleiben erhalten. |
| S1-03 | ST-01, ST-10 | Auf einem Linux-Host mit standardmäßig einem aktiven Entwicklungsjob und deterministischem Scheduler arbeiten; nur bereite autorisierte Jobs auswählen. Mehrere registrierte Projekte sequenziell bedienen. | Jobs aus zwei Projekten einreihen; keine unbeabsichtigte Parallelität oder Fremdprojektänderung. |
| S1-04 | ST-07 | Echten Codex über unterstützte nichtinteraktive Schnittstelle mit explizitem Arbeitsbereich, Rechten und Jobidentität starten; Adaptervertrag von Kontrolllogik trennen. Mock dient Entwicklung/Tests, nicht Nutzerabnahme. | Realer autorisierter Codex-Job liefert identifizierten Kandidaten; Mock prüft Fehler. |
| S1-05 | ST-01, ST-09 | Tatsächliche Prozessidentität, Start/Ende, strukturierte Ereignisse, letzten Fortschritt und Timeout erfassen; Ausführungs- von Prüffehler unterscheiden. Hänger erkennen ohne bloßes Schweigen als Fehlerbeweis. | Exit, ungültiges Ereignis und begrenzten Hänger simulieren; richtige Zustände beobachten. |
| S1-06 | ST-03, ST-06 | Unterstützte Rate-Limit-, Abonnementquota-, Kostenbudget-, Authentifizierungs-, Netz- und unbekannte Fehler getrennt klassifizieren; exakte Quota/Reset nicht aus undokumentierten Signalen ableiten. | Jede Fehlerart simulieren; richtige Klasse, konservatives Verhalten und klare Erklärung. |
| S1-07 | ST-06, ST-03 | Bei Quota-Erschöpfung Arbeitsbereich/Fortschritt erhalten, betroffene neue Starts stoppen, WAITING_FOR_QUOTA oder gleichwertig blockiert. Unterstützten Reset-/Retry-Zeitpunkt mit Herkunft oder unbekannt speichern. Keine schnellen Probeaufrufe, Kontowechsel oder Umgehung. | Quota simulieren; keine weiteren betroffenen Aufrufe bis zulässiger Freigabe; unbekannter Zeitpunkt sichtbar. |
| S1-08 | ST-02, ST-06, ST-09 | Nur automatisch fortsetzen, wenn unterstützter Verfügbarkeitsnachweis, Policy, Budget und Jobrevision gültig bleiben; sonst explizite manuelle Fortsetzung. Codex-Sitzungsreferenz soweit unterstützt wiederverwenden, sonst aus geprüftem externem Kontext fortsetzen; keine exakte interne Fortsetzung behaupten. | Bekannte Reset-/Verfügbarkeit und widerrufene Freigabe testen; unbekannter Reset wartet auf Bediener. Job-ID bleibt. |
| S1-09 | ST-02, ST-05 | Checkpoints mit Job/Versuch, Git-Basis und Kandidat bzw. gesichertem Diff, Arbeitsbereich, unterstützter Sitzungsreferenz, letztem beobachteten Zustand, Restarbeit, Kriterien und Diagnose. Vollständigkeit prüfen; letzten gültigen Checkpoint erhalten. Keine Teiländerung auf main committen. | Mitten in Änderung unterbrechen, letzten gültigen Checkpoint wiederherstellen oder fehlenden/ungeprüften Inhalt markieren; Quellbranch intakt. |
| S1-10 | ST-02 | Nach Agent-, Manager- oder Host-Unterbrechung Worker und Kandidat abgleichen; Doppelversuche und unklare Nebenwirkungen vermeiden. Fehlernachweise erhalten; bei Unklarheit blockieren. | Agent-/Managerabsturz und Hostneustart einschließlich verwaistem Worker; kein Doppelstart. |
| S1-11 | ST-03, ST-10 | Externe Laufzeit-, CPU-/RAM-/Prozess-/Speichergrenzen passend zur gewählten Ausführungsgrenze; konfigurierbare Retry-Grenze und Backoff. Verbrauch und nicht unterstützte Limits erfassen; bei fehlender Pflichtgrenze blockieren. | Wegwerflimits und Retry-Grenze überschreiten; Prozessbaum kontrolliert; keine Endlosschleife. |
| S1-12 | ST-03, ST-08 | Vorhandene autorisierte Codex-Anmeldung nur über unterstützte Mechanismen nutzen. Keine Geheimnisse anfordern/protokollieren; kein kostenpflichtiger API-Fallback oder Mehrausgabe ohne explizite Freigabe. | Logs/Konfiguration prüfen und Auth-/Budgetfehler simulieren; keine Geheimnisoffenlegung oder Fallback. |
| S1-13 | ST-08 | Separaten Jobarbeitsbereich und minimale Ausführungsrechte zum Schutz von Host, Fremdprojekten, Managerzustand und Abnahmetests. Worktree allein keine Isolation; Netz und Credentials begrenzen. Keine Root-Ausführung. | Negative Zugriffstests mit synthetischen Dateien; Kontroll-/Test-/Fremdprojektschreiben und unerlaubten Netzausgang verweigern. |
| S1-14 | ST-04, ST-05 | Eigentümergewählte Build-/Testbefehle unabhängig von Codex am identifizierten Kandidaten unter geschützten Kriterien und isoliertem Prüfkontext ausführen. Exit, Konfiguration und Ausgabe erfassen; Agent-Exit null genügt nicht. | Mock meldet Erfolg bei fehlgeschlagenem Test; ablehnen. Bestandener Kandidat an exakte Revision/Prüfsumme gebunden. |
| S1-15 | ST-04, ST-09 | Implementierungsende, Prüfergebnis und Abnahme getrennt sichtbar. Mensch prüft und entscheidet Merge/Release; kein automatischer main-Push, Merge, Veröffentlichung oder Policy-/Testabschwächung. Fehler führen zu blockiert/fehlgeschlagen und begrenzter manuell autorisierter Korrektur. | Test scheitert, Freigabe fehlt oder Kandidat ändert sich; kein falsches COMPLETED oder Merge. |
| S1-16 | ST-09 | Dokumentierte CLI für submit, list, status, quota, pause, resume, cancel, logs/reports und Dienststatus. Pause verhindert neue Arbeit und ermöglicht sichere Unterbrechung soweit unterstützt, keine Garantie sofortigen Einfrierens. Cancel terminal nach dokumentiertem Workerzustand. | Bediener kann ohne Datenbankedit eingreifen; abgebrochener Job startet nie automatisch. |
| S1-17 | ST-05, ST-09 | Kurzen menschenlesbaren Bericht und strukturierte Nachweise je Job/Versuch erstellen: Zeiten, Status, Agent/Version, Revision, Unterbrechungen, Verbrauch falls bekannt, Prüfungen, offene Punkte und nächste Aktion; Geheimnisse redigieren. | Erfolgreichen und unterbrochenen Job aus gespeicherten Nachweisen rekonstruieren. |
| S1-18 | ST-02, ST-10 | Installation, Start/Stopp, Dienstneustart, Konfiguration, Backup/Restore und sicheres Update auf einem Linux-Referenzsystem dokumentieren. Dauerzustand außerhalb Quellcheckout; Restore testen. Vorhandene Linux-Werkzeuge bevorzugen. | Neuinstallation, Neustart und Restore auf dokumentierter Referenzumgebung testen. |
| S1-19 | ST-11, ST-10 | Praktischen Nutzen an kleinem risikoarmen SASD-Pilot nach Laborabnahme demonstrieren. Setup-/Wartungsaufwand, manuelle Eingriffe, abgenommene Jobs und bewältigte Unterbrechungen messen. Keine willkürlichen Leistungsziele vor Baseline. | Mindestens ein realer begrenzter Pilotjob unabhängig geprüft und menschlich begutachtet; manuellen Aufwand vergleichen und Erkenntnisse dokumentieren. |

## 5. Lebenszyklus und Nutzungsszenarien

Beispielhafte Mindestzustände: QUEUED, RUNNING, WAITING_FOR_QUOTA, PAUSED, RECOVERY_REQUIRED, VERIFYING, AWAITING_APPROVAL, BLOCKED, FAILED, CANCELLED, COMPLETED. Auf bestehende konzeptionelle Zustandsmaschine abbilden (QUEUED = CREATED/WAITING/READY je nach Lage; TESTING = VERIFYING). WAITING_FOR_QUOTA ist expliziter Grund/Zustand, kein Abschluss. Unterbrechung ist nicht automatisch Fehlschlag; erfolgreicher Prozess keine Abnahme. Endzustände nicht stillschweigend neu öffnen. Explizite Zustands-/Ereignissemantik gehört ins Pflichtenheft Stufe 1.

Normal: einreichen → validieren/einreihen → ausführen → prüfen → Review → abschließen. Quota: ausführen → Checkpoint → warten → Zulässigkeit und Befugnis prüfen → abgleichen → fortsetzen → verifizieren. Absturz: Manager neu starten → tatsächlichen Prozess/Arbeitsbereich abgleichen → fortsetzen/wiederholen/blockieren. Testfehler: Kandidat/Nachweise erhalten → berichten/blockieren → Eigentümer genehmigt begrenzte Korrektur oder schließt Job. Unbekannte Anbietersignale benötigen manuellen Eingriff; konservativ nutzbarer Betrieb ist wichtiger als spekulative Automatisierung.

## 6. Nichtfunktionale Prioritäten

Zuverlässigkeit, sichtbarer Zustand, minimale Rechte und geringer Aufwand sind wichtiger als Durchsatz. Kleine Konfiguration, konservative Defaults, verwertbare Fehlermeldungen. Git, Linux-Dienstüberwachung und vorhandene Speichermechanismen bei nachgewiesener Passung nutzen. Entwurfsansätze: systemd-Dienst, SQLite-Queue und unterstützte strukturierte Codex CLI-/SDK-/App-Server-Schnittstellen; nicht verbindlich gewählt. Verfügbarkeit und Quota-Semantik an installierter Version und zulässigem Konto prüfen; keine interaktive UI auslesen oder Resetzeit voraussetzen. Kein blindes erzwungenes Prozessbeenden als normale Recovery.

## 7. Abnahmetore und Arbeitsfolge

A. Fokussierte Wiederverwendungsprüfung: Symphony, Issue-Orchestrator und AgentFlow auf kleinsten passenden Pfad vergleichen, dazu offizielle Codex-Schnittstelle; Agentic SOP bei Restlücken. Übernahme/Konfiguration/Wiederverwendung erfassen; kein vollständiges Audit aller Kandidaten vor begrenzter Entwicklungsentscheidung erzwingen.

B. Durchgängiger Mock-Prototyp: persistente Queue, deterministischer Manager, kontrollierter Executor, Lebenszyklus, Verifikation und Nachweise. Abbruch, keine Doppelstarts, Neustart und Quota-Simulation nachweisen.

C. Echte Integration: unterstützter Codex-Adapter, verifizierte Isolation, Authentifizierung und Quota-Behandlung, unabhängiger Build/Test und Eigentümerreview. Autorisierte risikoarme Wegwerfaufgaben verwenden; keine exakte Quota-Überwachung behaupten, wenn Anbieter sie nicht liefert.

D. Praktischer Pilot: echten SASD-Job ausführen und Unterbrechung/Recovery mit kontrollierter Fehlereinbringung demonstrieren. Betriebsdokumentation und Messbasis schaffen. Eigentümer nimmt Stufe 1 ausdrücklich ab; Stufe 2 basiert auf gemessenen Erfahrungen statt Funktionszahl.

Pflichtnachweise bestehen oder werden vom Eigentümer formal neu spezifiziert; fehlende/ungeprüfte Sicherheitskontrollen nicht bloß zur Beschleunigung aufheben. Keine Implementierungsfreigabe durch diesen Lastenheftentwurf. Siehe [Testkatalog](../evaluation/TEST-CATALOG.de.md), [Sicherheitskonzept](../security/SECURITY-CONCEPT.de.md), [SDM-Spezifikationen](../components/sdm/README.de.md).

## 8. Offene Entwurfsfragen für das Pflichtenheft

Welche unterstützte Codex-Schnittstelle bietet verlässliche Ereignisse, Sitzungsfortsetzung und Quota-Informationen? Welche lokale Isolation ermöglicht erforderliche Authentifizierung ohne übermäßige Rechte? Welche Persistenz genügt für Neustartkonsistenz und Backup? Wie werden sichere Pause, abgebrochene aber laufende Prozesse und unklare externe Nebenwirkungen dargestellt? Welches risikoarme SASD-Projekt und welche Abnahmefixture dienen als Pilot? Welche harten Ressourcenlimits passen zum tatsächlichen Linux-Host? Vor einschlägiger Implementierung klären; Stufe 1 nicht um sachfremde Stufe-2-Fragen erweitern.
