# Council Agent

**Ein Multiperspektiven-Reviewer für [OpenCode](https://opencode.ai), der überprüfbare Befunde liefert statt Meinungen.**

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md) · Deutsch

Council lässt denselben Agenten ein Artefakt durch mehrere unvereinbare Brillen betrachten — Advocatus Diaboli, Neuling am ersten Tag, erschöpfter Nutzer um 3 Uhr nachts, feindseliger Nutzer, Auditor, Security-Engineer, Jurist, On-Call, Maintainer — und macht daraus einen priorisierten Bericht.

`council-lead` kann zusätzlich mehrere Council-Gehirne auf verschiedene Modelle verteilen und ihre Berichte zusammenführen: Konsens erhöht die Sicherheit, Widersprüche werden zu Entscheidungspunkten.

## Warum

Die meisten Reviews haben eine Stimme, und eine Stimme hat blinde Flecken. Council zwingt das Artefakt durch Perspektiven, die sich konstruktionsbedingt widersprechen, und macht jede Aussage prüfbar: Ort, Szenario, Erwartung vs. Realität, wie man es verifiziert.

## Inhalt

- `agents/council.md` — das Reviewer-Gehirn. Nur Lesen. Erst Steelman, dann Rollen, dann Kreuzverhör. Ausgabe: Blockers / Should fix / Disagreements / Not checked.
- `agents/council-lead.md` — der Leiter. Kartiert das Projekt, wählt Rollen und Modelle, startet mehrere `council`-Instanzen parallel und führt ihre Berichte zusammen.

## Installation

Kopiere die Dateien in eines dieser Verzeichnisse:

```text
.opencode/agents/          # nur das aktuelle Projekt
~/.config/opencode/agents/ # global, alle Projekte
```

OpenCode lädt Agenten im laufenden Betrieb neu — kein Neustart nötig.

## Nutzung

- Wähle `council-lead` als primären Agenten der Sitzung und bitte ihn, ein Projekt zu prüfen.
- Oder starte `council` als Subagenten auf einem konkreten Artefakt.
- Modi: `quick`, `council` (Standard), `as <role>`, `red team`, `steelman`.

## Die Rollen

- **Antagonisten** — Advocatus Diaboli, Steelman, Red Team, „beweis es"-Skeptiker.
- **Nutzer** — Neuling am ersten Tag, erschöpft um 3 Uhr, feindseliger Nutzer, Nutzer mit Barrierefreiheits-Einschränkungen, kultureller Außenseiter.
- **Professionelle Brillen** — Auditor, Security-Engineer, Jurist, On-Call, Lasttests, Chaos-Engineer, Maintainer zwei Jahre später, Archivar.
- **Produktrollen** — wer bezahlt, Wettbewerber, Skandaljournalist, Datenschutz-Paranoid.

## Modellpolitik

`council-lead` klassifiziert Modelle zur Laufzeit nach Preis aus dem OpenCode-Katalog, nie aus dem Gedächtnis:

- lokale Modelle — kostenlos, aber langsamer und schwächer bei langem Kontext;
- kostenlose Cloud-Modelle — für parallele Breite;
- bezahlte Modelle — nur mit ausdrücklicher Zustimmung.

## Demo

![Council prüft ein kleines Python-Skript](docs/assets/terminal-demo.svg)

Das geprüfte Beispiel: [`examples/buggy_invoice.py`](examples/buggy_invoice.py).

## Lizenz

MIT. Siehe [LICENSE](LICENSE).
