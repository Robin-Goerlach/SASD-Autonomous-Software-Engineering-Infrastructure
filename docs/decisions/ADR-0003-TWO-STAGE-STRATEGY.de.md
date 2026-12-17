# ADR-0003: Zweistufenstrategie und Kapazitätsgrundsatz

[English](ADR-0003-TWO-STAGE-STRATEGY.md)

**Status:** Am 16.12.2026 bestätigt; am 17.12.2026 präzisiert durch [ADR-0004](ADR-0004-INCREMENTAL-IMPLEMENTATION.de.md), ersetzt eigenständigen Mock-Meilenstein. Historische Begründung unten erhalten; Aufträge weiterhin freigabepflichtig.

## Kontext und Entscheidung
Eine vollständige ASEI-Plattform vor operativer Nutzung verzögert Lernen und droht knappe Entwicklungskapazität zu verbrauchen. Eigentümer bestätigte zwei Produktstufen und den Grundsatz: **ASEI soll unsere Entwicklungskapazität vervielfachen, nicht selbst zu ihrem größten Verbraucher werden.**

Stufe 1 ist kleiner praktischer Linux-SDM mit echtem Codex, dauerhafter Queue, Prozessüberwachung, Quota-bewusster Unterbrechung/Recovery, CLI, unabhängigen Tests und menschlicher Kontrolle. Mock ist Testzwischenmeilenstein. Stufe 2 erweitert auf Basis gemessener Erfahrungen; kein vorzeitiges Dashboard, komplexer Graph, Cluster, mehrere echte Anbieter oder zusätzliche Plattform erforderlich.

## Alternativen und Folgen
Als Anfangsstrategie verworfen: breite Plattform zuerst, reine Mock-Erstlieferung, erschöpfendes Marktaudit vor begrenzter Implementierungsentscheidung. Fokussierte Phase-0-Forschung, Wiederverwendung und Eigentümerfreigabe bleiben; Sicherheit und unabhängige Prüfung nicht zugunsten Geschwindigkeit opfern. Breite Anforderungen bleiben Langfristziele; [Lastenheft Stufe 1](../requirements/STAGE-1-STAKEHOLDER-REQUIREMENTS.de.md) definiert vorgeschlagenen Erstumfang. Bedienaufwand und real abgenommene Jobs vor Ausbau erfassen. Keine Freigabe von Produktionscode, Technologie oder Release durch diese Entscheidung.
