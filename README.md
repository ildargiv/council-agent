# Council Agent

**A multi-perspective reviewer for [OpenCode](https://opencode.ai) that returns verifiable findings, not opinions.**

English · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md) · [Deutsch](README.de.md)

Council makes one agent look at the same artifact through several incompatible lenses — devil's advocate, first-day user, exhausted user at 3am, hostile user, auditor, security engineer, lawyer, on-call engineer, maintainer — and turns that into a prioritized report.

`council-lead` can then fan out several Council brains on different models and synthesize their reports: consensus raises confidence, contradictions become decision points.

## Why

Most reviews produce one voice, and one voice has blind spots. Council forces the artifact through perspectives that disagree by design, then makes every claim checkable: location, scenario, expected vs actual, how to verify.

## What's inside

- `agents/council.md` — the reviewer brain. Read-only. Steelman first, then roles, then cross-examination. Output: Blockers / Should fix / Disagreements / Not checked.
- `agents/council-lead.md` — the lead. Maps the project, picks roles and models, launches several `council` instances in parallel, and merges their reports.

## Install

Copy the files into one of these directories:

```text
.opencode/agents/          # current project only
~/.config/opencode/agents/ # global, all projects
```

OpenCode hot-reloads agents — no restart needed.

## Usage

- Select `council-lead` as the session's primary agent and ask it to review a project.
- Or run `council` as a subagent on a specific artifact.
- Modes: `quick`, `council` (default), `as <role>`, `red team`, `steelman`.

## The roles

- **Antagonists** — devil's advocate, steelman, red team, "prove it" skeptic.
- **Users** — first-day newcomer, exhausted at 3am, hostile user, accessibility-constrained user, cultural outsider.
- **Professional lenses** — auditor, security engineer, lawyer, on-call engineer, load engineer, chaos engineer, maintainer two years later, archivist.
- **Product roles** — the person who pays, competitor, scandal journalist, privacy paranoid.

## Model policy

`council-lead` classifies models by price from the OpenCode catalog at runtime, never from memory:

- local models — free, but slower and weaker on long context;
- free cloud models — for parallel breadth;
- paid models — only with explicit consent.

## Demo

![Council reviewing a small Python script](docs/assets/terminal-demo.svg)

The example under review: [`examples/buggy_invoice.py`](examples/buggy_invoice.py).

## License

MIT. See [LICENSE](LICENSE).
