# Agentenadapter-Vertrag

[English](AGENT-INTERFACE.md)

> Arbeitsentwurf des Vertrags · aktualisiert 17.12.2026 · Teilimplementierungsnachweise unten; keine Betriebsabnahme behauptet.

## Kandidatenoperationen
| Operation | Vertrag |
| --- | --- |
| discover_capabilities | Unterstützte Ausführung, Abbruch, Verbrauch, Checkpoint und Resume melden; Version und Unbekannt-Zustände |
| validate_job | Kompatibilität bestätigen, keine Befugnis |
| submit_job | Job-/Versuchs-ID, begrenzten Arbeitsbereich und genehmigte Parameter erhalten; Ausführungshandle liefern |
| get_status | Strukturierte Beobachtungen mit Zeit, keine eigene Abnahme |
| get_usage | Werte, Einheiten, Quelle, Aktualität, bekannt/unbekannt und Limits |
| request_checkpoint | Verfügbare Export-/Artefaktmetadaten oder ausdrücklich nicht unterstützt |
| cancel_job | Beendigung anfordern; angefordert von beobachtet beendet unterscheiden |
| collect_artifacts / collect_diagnostics | Identifizierte Ergebnisse und redigierte Fehlerdetails liefern |

Keine Methode impliziert Anbieterunterstützung. Adapterfehler stabilen Klassen zuordnen, Originaldiagnosen sicher erhalten und beliebigen Text nicht als Befugnis parsen. Echte Integration nutzt unterstützte strukturierte Schnittstellen und beachtet Anbieterbedingungen. Codex CLI/SDK/App-Server sind Untersuchungsziele, keine festgelegten Abhängigkeiten.

## Testfixtures (kein Produktmeilenstein)
Deterministisch konfigurierbare Ergebnisse: normales Artefakt, fehlgeschlagene Prüfung, Absturz, Hänger, Quota-Erschöpfung, verzögerte Verfügbarkeit, ungültiger Status und Abbruch. Mock verbraucht keine Modellnutzung und ermöglicht isolierte Fehlereinbringung. Portable Übergabe nutzt Jobspezifikation und Checkpoint, keine privaten Gedankengänge oder vermeintlich übertragbare Sitzung. Datenklassifikation und Autorisierung für anderen Anbieter neu prüfen.


## Anbieterunabhängigkeit und Erstimplementierung (17.12.2026)
Kern ist kein Codex-Wrapper. SDM besitzt Jobidentität, Befugnis, Scheduling, persistenten Zustand, Ressourcenpolicy, Checkpoint und Nachweise. Generischer Executor besitzt OS-Ausführung, nicht Anbietersemantik. Adapter bildet unterstützte Anbieterschnittstelle auf obigen Vertrag ab; vergibt keine Befugnis. Erster echter Adapter Codex gemeinsam mit generischem Executor. Claude Code Kandidat als zweiter echter Adapter; kein Code oder nachgewiesenes Verhalten. Test-Doubles nur für konkrete Fehlerpfade.

Adapteridentität (Anbieter, Implementierungsversion, Executable/Version, unterstütztes Protokoll und Modell soweit bekannt), Fähigkeits-Snapshot, Authreferenz (kein Geheimnis), anbieterspezifische opake Sitzungsref und Rohereignisherkunft gehören zum Versuch. Normalisierte Ereignisse mit Schema/Version, Zeit, Versuch, Quelle, Typ, Payload speichern; redigierte Originaldiagnose zur Fehlersuche erhalten. Prozessstatus, Anbietermeldung, Rate/Quota/Kosten und Verifikation getrennt normalisieren. SUPPORTED, UNSUPPORTED, UNKNOWN und TEMPORARILY_UNAVAILABLE unterscheiden; fehlende Fähigkeit erfüllt keine Pflichtanforderung. Bezahlte API, Abonnement, Anfragerate und lokale Limits nicht gleichsetzen. Unbekannter Reset bleibt unbekannt. Unterstütztes Sitzungsresume nur für kompatiblen Anbieter/Sitzung/Konto/Workspace. Angeforderter Abbruch ist kein beobachtetes Ende; tatsächlichen Prozess generisch abgleichen.

Vertragsklarstellung: submit_job erhält unveränderlichen genehmigten Job/Versuch, effektive Projektidentität/-umgebung, expliziten Workspace/Limits und aufgelöste Adapterparameter. validate_job prüft Fähigkeiten, keine Befugnis. Adapter darf Repositoryanweisungen/genehmigtes Promptformat übersetzen, nie Auftragsumfang neu definieren. collect_artifacts liefert Digests/Herkunft; unabhängiger Prüfer entscheidet Korrektheit. Neuer Adapter soll für gewöhnlichen Anbieterersatz keine Änderungen an Job/Zustandsmaschine, SQLite-Schemasemantik, Scheduler, Prozesssupervisor, Prüfer, Berichten oder Policy brauchen; Erweiterungen versionierter Fähigkeitsverträge brauchen geprüft rückwärtskompatible Änderung oder Migration. Adapter explizit/vertrauenswürdig laden; kein beliebiges Executable aus untrusted Repo-Konfig.

Illustrative Nutzerkonfiguration (kein verbindliches Schema):
```toml
[agent]
provider = "codex"
executable = "/path/to/codex"
```
Für spätere unterstützte Claude-Code-Installation provider = "claude-code" und executable = "/path/to/claude"; unterstützte Anmeldung separat. Optionale projektspezifische Auswahl späterer Entwurf. Anbieterwechsel ändert nicht implizit Umfang, Netz, Budget oder Credentials. Bestehende Jobs behalten dokumentierten Adapter; Wechsel erzeugt neuen Versuch nach Freigabe, Datenklassifikation und Checkpoint-Kompatibilitätsprüfung. Keine portable Anbietersitzung versprechen. Genehmigten externen Kontext übertragen: Jobspezifikation, Repo/Basis, gesicherte Änderungen inkl. relevanter ungetrackter Artefakte, offene Entscheidungen, Tests, Kriterien/Limits; keine privaten Denkprozesse/Credentials. Übergabe ist keine Quota-Umgehung.

Verifikation: normaler Befehl und Codex über gemeinsamen Executor; Vertrags-/Negativfähigkeitstests mit Fixtures, dann zweiter echter Adapter mit gleicher begrenzter Aufgabe und geschützten Abnahmechecks; Kernänderungen messen und Grenzen dokumentieren. Keine Anbieterportabilität behaupten ohne zweiten echten Adapternachweis. Anbieteranmeldung, Abrechnung, Freigaben, Events und Sitzungen an installierten Versionen/offizieller Doku prüfen; keine Gleichwertigkeit Claude/Codex behaupten. Siehe [Lastenheft Stufe 1](../../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md) und [Implementierungsbriefing](../../strategy/IMPLEMENTATION-BRIEF.de.md).

## Teilimplementierung des Codex-Protokolls (17.12.2026)

Das Offline-Modul codex_events fasst begrenztes stdout-JSONL für einen neuen einzelnen Turn zusammen. Es erkennt dokumentierte Lebenszyklus-/Item-/Fehlerstrukturen, meldet keine positiven Abschlussnachweise aus unvollständiger oder mehrdeutiger Erfassung und gibt ausschließlich Status/Zähler aus. Quelle: https://learn.chatgpt.com/docs/non-interactive-mode (eingesehen am 17.12.2026). Es startet Codex nicht, validiert nicht sämtliche Nutzdatenfelder, ermittelt keine Anbieterquoten, speichert keine Sitzungen und erteilt keine Befugnis. Noch kein vollständiger Adapter oder Portabilitätsnachweis. Umfang und Tests siehe [Entwicklernachweis](FIRST-INCREMENT.de.md).

## Anbieterneutraler stdin-Transport (17.12.2026)

Der generische Executor kann jetzt begrenzte unveränderliche Bytes über nichtblockierendes stdin zuführen und gleichzeitig stdout und stderr auslesen. Er meldet angeforderte/geschriebene Byteanzahl und Transportstatus im Speicher. Vollständig geschriebene Bytes sind kein Empfangs- oder Abnahmenachweis. Weder Prompts in argv/Umgebung noch neue Roheingabepersistenz werden eingeführt; ein Kind kann Eingaben weiterhin ausgeben oder übertragen. Der spätere Codex-Adapter muss den stdin-Vertrag der installierten CLI prüfen und tatsächliche freigegebene Eingabe und Aufruf an den Versuch binden. Kein echter Adapterstart, keine Zugangsdatenverarbeitung, Isolation oder dauerhafte stdin-Metadaten etabliert. Siehe [Entwicklernachweis](FIRST-INCREMENT.de.md).

Schema 6 speichert nun die drei Eingabetransport-Metadatenfelder gemeinsam mit Prozessbeobachtungen und zeigt sie in Berichten. Historisches NULL bedeutet fehlenden Nachweis, im Unterschied zu NOT_REQUESTED. Keine Speicherung von Prompt-Inhalten durch diese Änderung, kein Empfangs- oder Auftragsabnahmenachweis. Siehe [Entwicklernachweis](FIRST-INCREMENT.de.md).

## Offline-Aufrufplan und -bindung (17.12.2026)

Der teilweise implementierte Codex-Adapter bereitet einen unveränderlichen Aufruf vor, mit festen dokumentierten Argumenten, begrenzten UTF-8-Prompt-Bytes für stdin, erwartetem Programm/-version, Arbeitsbereich, Laufzeitprofildigest und Ressourcengrenzen. Die anbieterneutrale InvocationBinding verbindet den versionierten Aufrufdigest mit exaktem Auftrag, Adapter und Spezifikation. Schema 7 speichert den Digest in Freigaben und Versuchen; gebundene Freigaben weisen fehlende/geänderte Bindungen bei Reservierung ab. Ungebundene Altzeilen bleiben reine Speichernachweise. Ein späterer realer Dispatcher muss eine Bindung verlangen, neu berechnen und tatsächliche Identität, Freigabe, Profil und Isolation beim Start erneut prüfen. Offline-Planung verifiziert weder Programm, Umgebung, Anbieteranmeldung, Arbeitsbereich noch Profil. Prompt wird durch diese Bindung nicht persistiert; ein Digest allein kann den Aufruf nicht rekonstruieren. Kombinierte Bewertung hält Anbieter- und Prozessbeobachtungen getrennt und beweist weder Empfang, Herkunft noch Abnahme. Kein Start oder Persistieren der Ergebniszusammenfassung implementiert. Siehe [Entwicklernachweis](FIRST-INCREMENT.de.md). Dokumentationsgrundlage: https://learn.chatgpt.com/docs/cli/reference und https://learn.chatgpt.com/docs/non-interactive-mode (eingesehen 17.12.2026).
