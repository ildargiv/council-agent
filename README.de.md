# Council Agent

**Ein Multiperspektiven-Reviewer für [OpenCode](https://opencode.ai), der überprüfbare Befunde liefert statt Meinungen.**

![License: MIT](https://img.shields.io/badge/license-MIT-f0b429) ![For OpenCode](https://img.shields.io/badge/for-OpenCode-67e8f9)

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md) · Deutsch · [Français](README.fr.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md)

**Website:** https://ildargiv.github.io/council-agent/

---

Council lässt denselben Agenten ein Artefakt durch mehrere unvereinbare Brillen betrachten — Advocatus Diaboli, Neuling am ersten Tag, erschöpfter Nutzer um 3 Uhr nachts, feindseliger Nutzer, Auditor, Security-Engineer, Jurist, On-Call, Maintainer — und macht daraus einen priorisierten Bericht.

Die meisten Reviews haben eine Stimme, und eine Stimme hat blinde Flecken. Council zwingt das Artefakt durch Perspektiven, die sich konstruktionsbedingt widersprechen, und macht jede Aussage prüfbar: **Ort, Szenario, Erwartung vs. Realität, wie man es verifiziert**. Es sagt nie nur „das könnte ein Problem sein".

## Warum Council

- **Erst Steelman.** Die stärkste Version deiner Absicht wird formuliert, bevor jemand angreift — so trifft die Kritik das Wirkliche, keinen Strohmann.
- **Evidenz oder kein Befund.** Jeder Befund trägt Ort, Szenario, Erwartung vs. Realität und einen Weg zur Überprüfung.
- **Widerspruch ist ein Feature.** Wenn zwei Rollen Gegenteiliges wollen, mittelt Council sie nicht. Es macht aus dem Konflikt eine Entscheidung mit einem Preis auf jeder Seite.
- **Es gewinnt nicht.** Ziel ist Klarheit für den Menschen, der entscheiden muss, nicht die längste Beschwerdeliste.

## Wie ein Lauf funktioniert

1. **Pass** — was ist das, für wen, was verspricht es. Drei bis fünf Zeilen.
2. **Steelman** — die stärkste Version der Absicht, vor jedem Angriff.
3. **Rollenauswahl** — welche Brillen zum Artefakt passen und warum. Eine Zeile pro Rolle.
4. **Lauf** — jede Rolle berichtet: was geprüft, was gefunden, was nicht gekonnt.
5. **Kreuzverhör** — wo Rollen sich widersprechen, wird der Konflikt zu einer Entscheidung mit Preis pro Seite.
6. **Sortieren** — `Blockers` → `Should fix` → `Polish` → `Open questions`.
7. **Urteil** — eine Zeile plus der nächste Schritt.

## Die Rollen

- **Antagonisten** — Advocatus Diaboli, Steelman, Red Team, „beweis es"-Skeptiker.
- **Nutzer** — Neuling am ersten Tag, erschöpft um 3 Uhr, feindseliger Nutzer, Nutzer mit Barrierefreiheits-Einschränkungen, kultureller Außenseiter.
- **Professionelle Brillen** — Auditor, Security-Engineer, Jurist, On-Call, Lasttests, Chaos-Engineer, Maintainer zwei Jahre später, Archivar.
- **Produktrollen** — wer bezahlt, Wettbewerber, Skandaljournalist, Datenschutz-Paranoid.

Council wählt 3–7 Rollen, die zum Artefakt passen. Ein CLI-Tool braucht nicht dieselben Brillen wie ein Zahlungsfluss oder ein öffentliches README.

## Modi

| Modus | Was er tut |
|---|---|
| `quick` | 3 Rollen, kurzer Bericht |
| `council` | Standard: 5–7 Rollen |
| `as <role>` | eine Brille, tief |
| `red team` | nur Angriff |
| `steelman` | nur Verteidigung |

## Multi-Brain-Modus

`council-lead` kann mehrere Council-Instanzen auf verschiedene Modelle verteilen und ihre Berichte zusammenführen. Jedes Gehirn bekommt einen Fokus, damit die Berichte nicht zu vier Kopien desselben Reviews werden:

| Gehirn | Fokus |
|---|---|
| A | Red Team — Advocatus Diaboli + Angriff |
| B | Nutzer — Neuling, erschöpft, feindselig, Barrierefreiheit |
| C | Betrieb — Auditor, On-Call, Maintainer, Chaos |
| D | Verteidigung — Steelman, Jurist, Wettbewerber, Datenschutz |

Der Wert liegt in der Synthese:

- **Konsens** (2+ unabhängige Gehirne) → hohe Sicherheit.
- **Befund eines einzelnen Gehirns** → prüfen, bevor man ihm traut.
- **Widerspruch** → wird nicht gemittelt. Er wird zu einer Entscheidung mit dem Preis jeder Option.

## Modellpolitik

`council-lead` klassifiziert Modelle zur Laufzeit nach Preis aus dem OpenCode-Katalog, nie aus dem Gedächtnis:

- **Lokale Modelle** — kostenlos, aber langsamer und schwächer bei langem Kontext. Ideal für kurze Ausschnitte und Entwürfe.
- **Kostenlose Cloud-Modelle** — für parallele Breite ohne Rechnung.
- **Bezahlte Modelle** — nur mit ausdrücklicher Zustimmung. Werden standardmäßig nie ausgegeben.

## Beispielbericht

Geprüft: [`examples/buggy_invoice.py`](examples/buggy_invoice.py) im `quick`-Modus.

![Council prüft ein kleines Python-Skript](docs/assets/terminal-demo.svg)

> **Urteil: needs work** — der Happy Path druckt, aber leere Eingabe, unehrliche Rabatte und gemischte Währungen erzeugen falsches Geld.
>
> **Blocker:** `average_invoice([])` teilt durch null; `apply_discount(data, 150)` erzeugt negative Rechnungen; USD und EUR werden summiert, als wären sie dieselbe Währung.

## Was im Repository liegt

```text
agents/
  council.md        # das Reviewer-Gehirn (nur Lesen)
  council-lead.md   # der Leiter: kartiert, wählt, startet, synthetisiert
docs/
  index.html        # die Landingpage (GitHub Pages)
  assets/           # Terminal-Demo
examples/
  buggy_invoice.py  # das Demo-Artefakt
```

## Installation

Kopiere die Agenten in eines dieser Verzeichnisse:

```text
.opencode/agents/          # nur das aktuelle Projekt
~/.config/opencode/agents/ # global, alle Projekte
```

OpenCode lädt Agenten im laufenden Betrieb neu — kein Neustart nötig. Keine Abhängigkeiten, kein Build: nur Markdown-Agenten.

## Nutzung

- Wähle `council-lead` als primären Agenten der Sitzung und bitte ihn, ein Projekt zu prüfen.
- Oder starte `council` als Subagenten auf einem konkreten Artefakt.
- Beispiele: `Prüfe diesen PR als Council`, `Red Team dieses API-Design`, `Prüfe dieses Dokument als Jurist`.

## FAQ

**Bearbeitet Council meinen Code?**
Nein. Der Reviewer läuft nur lesend (`edit` ist per Berechtigung verweigert). Er berichtet; du entscheidest.

**Was kann ich prüfen lassen?**
Code, Diffs, Dokumente, Prompts, UI-Spezifikationen, Schemata, Datensätze, READMEs.

**Wie viele Rollen laufen?**
3–7 pro Lauf, je nach Modus und Artefakt.

**Wird mein Code irgendwohin gesendet?**
Er läuft in deiner OpenCode-Sitzung auf dem von dir konfigurierten Modell. Es gibt keinen externen Dienst.

**Wie bekomme ich den Multi-Brain-Modus?**
Wähle `council-lead`. Er schlägt eine Liste aus Modellen und Fokusen vor und fragt vor Ausgaben.

**Kann ich eigene Rollen hinzufügen?**
Ja. Bearbeite den Rollenkatalog in `agents/council.md`.

## Grenzen

- Es ist ein Reviewer, keine vollständige Testsuite. Es kann sichere Prüfungen ausführen, ersetzt aber kein CI.
- Befunde, die nicht verifiziert werden konnten, werden als **Not checked** markiert statt erfunden.
- Die Qualität der Personas hängt vom Modell ab. Schwache Modelle können in Persona-Theater abrutschen.
- Es trifft keine Produktentscheidungen für dich. Es macht Kompromisse sichtbar.

## Lizenz

MIT. Siehe [LICENSE](LICENSE).
