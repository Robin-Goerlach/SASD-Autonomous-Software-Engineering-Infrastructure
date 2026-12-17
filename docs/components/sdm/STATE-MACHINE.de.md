# SDM-Jobzustandsmaschine

[English](STATE-MACHINE.md)

> Arbeitsentwurf Phase 0 · 16.12.2026 · Keine Implementierung oder Testergebnisse behauptet.

## Vorgeschlagene Übergänge
Kandidatenmodell zum Review, keine laufende Implementierung. Jeder Übergang speichert Jobrevision, Versuch, alten/neuen Zustand, Akteur, Grund, Policy und Zeitpunkt. Atomares Compare-and-set lehnt veraltete Updates ab.

| Von | Nach | Voraussetzungen |
| --- | --- | --- |
| CREATED | WAITING / READY / BLOCKED | Gültige Spezifikation; Abhängigkeiten und Autorisierung geprüft |
| WAITING | READY / BLOCKED | Abhängigkeiten erfüllt oder Fehler benötigt Entscheidung |
| READY | RUNNING | Gültige Befugnis, Limits, Arbeitsbereich; dauerhafter Versuch vor Start |
| RUNNING | VERIFYING | Worker beendet/abgeglichen, Kandidat identifiziert; nicht bloß behauptet |
| RUNNING / VERIFYING | PAUSED / RECOVERY_REQUIRED / BLOCKED | Klassifizierte Unterbrechung, unklarer Zustand oder Eskalation |
| VERIFYING | AWAITING_APPROVAL / COMPLETED | Alle einschlägigen Prüfungen bestanden, Freigabebedingung bestimmt |
| VERIFYING | BLOCKED / FAILED | Pflichtnachweis fehlt/scheitert; Korrektur braucht begrenzte Autorisierung |
| AWAITING_APPROVAL | COMPLETED / BLOCKED | Exakter Kandidat genehmigt oder abgelehnt/veraltet |
| PAUSED / RECOVERY_REQUIRED / BLOCKED | WAITING / READY / VERIFYING | Abgleich, gültiger Umfang, Limits und Befugnisse; zustandsspezifisch sichere Fortsetzung |
| Nichtterminal | CANCELLED | Abbruchbefugnis; keine weitere Zuteilung; offene Nebenwirkungen erfasst |
| Nichtterminal | FAILED | Terminaler nicht behebbarer Fehler oder ausgeschöpfte Wiederholungen |

COMPLETED, FAILED und CANCELLED sind terminal. Wiedereröffnung braucht neuen Job oder ausdrücklich definierten Revisions-/Versuchsablauf; keine implizite Wiederbelebung. Abbruch aktiver Prozesse kann bis beobachteter Beendigung einen ausstehenden Abbruchdatensatz benötigen; Beendigung nicht vor Beobachtung als bestätigt darstellen.

## Invarianten
Ein aktiver Ausführungsversuch je Job außer expliziten parallelen Teiljobs. Nur unabhängig verifizierter identifizierter Kandidat mit erforderlicher Freigabe erreicht COMPLETED. Fehlende Befugnisse oder unklare gefährliche Nebenwirkungen blockieren. Neustart gleicht Workeridentität und Artefaktzustand ab. Retry erzeugt neuen Versuch und verbraucht Budget. Detaillierte Ereignis-/Zustandsübergänge und Parallelitätstests vor Code ratifizieren.


## Quota-Zustand Stufe 1
Stufe 1 verlangt sichtbares WAITING_FOR_QUOTA (expliziter Zustand oder typisierter PAUSED-Grund). Bei unterstütztem Erschöpfungssignal Ursache, Checkpoint und bekannten Zulässigkeitszeitpunkt/Quelle oder UNKNOWN speichern; betroffene Arbeit nicht starten. Fortsetzung nur nach unterstütztem Zulässigkeitsnachweis oder explizit autorisierter Bedieneraktion mit Policy-/Budget-/Revisionsprüfung und Abgleich. QUEUED ist Darstellungsgruppe von CREATED/WAITING/READY, keine Autorisierungsumgehung. Siehe S1-06–S1-10 im [Lastenheft Stufe 1](../../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md).

## Iterations- und Lebenszyklusinvarianten
Vor erster realer Nutzung Absicht und eindeutigen Versuch persistent speichern; Absturz zwischen Absicht und Start/Beobachtung wird RECOVERY_REQUIRED und verbietet blinden Retry. Expliziten ausstehenden Abbruch bis Prozesszustand geklärt. Blockierender DR typisierter BLOCKED-Grund; erst dokumentierte autorisierte Entscheidung/Revalidierung erlaubt Fortsetzung. Migration/Import bleibt global dispatchgesperrt bis exklusiver Besitz/Abgleich. Anbieterwechsel neuer Versuch; keine implizite Sitzungsportabilität. Erste Iteration darf manuelle Recovery benötigen, aber keine Kontinuität vortäuschen. Siehe [Implementierungsbriefing](../../strategy/IMPLEMENTATION-BRIEF.de.md).
