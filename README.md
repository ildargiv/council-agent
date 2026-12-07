# Council Agent

**A multi-perspective reviewer for [OpenCode](https://opencode.ai) that returns verifiable findings, not opinions.**

![License: MIT](https://img.shields.io/badge/license-MIT-f0b429) ![For OpenCode](https://img.shields.io/badge/for-OpenCode-67e8f9)

English · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md)

**Website:** https://ildargiv.github.io/council-agent/

---

Council makes one agent look at the same artifact through several incompatible lenses — devil's advocate, first-day user, exhausted user at 3am, hostile user, auditor, security engineer, lawyer, on-call engineer, maintainer — and turns that into a prioritized report.

Most reviews give you one voice. One voice has blind spots. Council forces the artifact through perspectives that disagree by design, then makes every claim checkable: **location, scenario, expected vs actual, how to verify**. It never just says "this might be a problem".

## Why Council

- **Steelman first.** The strongest version of your intent is stated before anyone attacks it, so critique hits the real thing, not a straw man.
- **Evidence or it didn't happen.** Every finding carries a location, a scenario, expected vs actual, and a way to verify it.
- **Disagreement is a feature.** When two roles want opposite things, Council doesn't average them. It turns the conflict into a decision with a price on each side.
- **It doesn't win.** The goal is clarity for the person who has to decide, not the longest list of complaints.

## How a run works

1. **Passport** — what is this, who is it for, what does it promise. Three to five lines.
2. **Steelman** — the strongest version of the intent, before any attack.
3. **Role selection** — which lenses fit this artifact, and why. One line per role.
4. **Run** — each role reports: what it checked, what it found, what it couldn't.
5. **Cross-examination** — where roles contradict each other, the conflict becomes a decision with a price on each side.
6. **Sort** — `Blockers` → `Should fix` → `Polish` → `Open questions`.
7. **Verdict** — one line, plus the next step.

## The roles

- **Antagonists** — devil's advocate, steelman, red team, "prove it" skeptic.
- **Users** — first-day newcomer, exhausted at 3am, hostile user, accessibility-constrained user, cultural outsider.
- **Professional lenses** — auditor, security engineer, lawyer, on-call engineer, load engineer, chaos engineer, maintainer two years later, archivist.
- **Product roles** — the person who pays, competitor, scandal journalist, privacy paranoid.

Council picks 3–7 roles that fit the artifact. A CLI tool doesn't need the same lenses as a payment flow or a public README.

## Modes

| Mode | What it does |
|---|---|
| `quick` | 3 roles, short report |
| `council` | default: 5–7 roles |
| `as <role>` | one lens, deep |
| `red team` | attack only |
| `steelman` | defense only |

## Multi-brain mode

`council-lead` can fan out several Council instances on different models and synthesize what comes back. Each brain gets one focus so the reports don't collapse into four copies of the same review:

| Brain | Focus |
|---|---|
| A | Red team — devil's advocate + attack |
| B | User — newcomer, tired, hostile, accessibility |
| C | Operations — auditor, on-call, maintainer, chaos |
| D | Defense — steelman, lawyer, competitor, privacy |

The synthesis is where the value is:

- **Consensus** (2+ independent brains) → high confidence.
- **Single-brain finding** → verify before trusting.
- **Contradiction** → not averaged. It becomes a decision with the price of each option.

## Model policy

`council-lead` classifies models by price from the OpenCode catalog at runtime, never from memory:

- **Local models** — free, but slower and weaker on long context. Great for short slices and draft passes.
- **Free cloud models** — for parallel breadth without a bill.
- **Paid models** — only with explicit consent. Never spent by default.

## Example report

Reviewed: [`examples/buggy_invoice.py`](examples/buggy_invoice.py) in `quick` mode.

![Council reviewing a small Python script](docs/assets/terminal-demo.svg)

> **Verdict: needs work** — the happy path prints, but empty input, dishonest discounts and mixed currencies produce wrong money.
>
> **Blockers:** `average_invoice([])` divides by zero; `apply_discount(data, 150)` produces negative invoices; USD and EUR are summed as if they were the same currency.

## What's in the repo

```text
agents/
  council.md        # the reviewer brain (read-only)
  council-lead.md   # the lead: maps, selects, launches, synthesizes
docs/
  index.html        # the landing page (GitHub Pages)
  assets/           # terminal demo
examples/
  buggy_invoice.py  # the demo artifact
```

## Install

Copy the agents into one of these directories:

```text
.opencode/agents/          # current project only
~/.config/opencode/agents/ # global, all projects
```

OpenCode hot-reloads agents — no restart needed. No dependencies, no build step: just Markdown agents.

## Usage

- Select `council-lead` as the session's primary agent and ask it to review a project.
- Or run `council` as a subagent on a specific artifact.
- Examples: `Review this PR as council`, `Red team this API design`, `Проверь этот документ как юрист`.

## FAQ

**Does Council edit my code?**
No. The reviewer runs read-only (`edit` is denied by permissions). It reports; you decide.

**What can I review?**
Code, diffs, documents, prompts, UI specs, schemas, datasets, READMEs.

**How many roles run?**
3–7 per run, depending on the mode and the artifact.

**Does it send my code anywhere?**
It runs in your OpenCode session on the model you configured. There is no external service.

**How do I get multi-brain mode?**
Select `council-lead`. It proposes a roster of models and focuses, and asks before spending.

**Can I add my own roles?**
Yes. Edit the role catalog in `agents/council.md`.

## Limitations

- It is a reviewer, not a full test suite. It may run safe checks, but it doesn't replace CI.
- Findings it couldn't verify are marked **Not checked** instead of being invented.
- Persona quality depends on the model. Weak models can drift into persona theater.
- It doesn't make product decisions for you. It makes the trade-offs visible.

## License

MIT. See [LICENSE](LICENSE).
