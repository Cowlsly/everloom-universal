<!-- cowlsly-labs-animated-banner -->
<p align="center"><img src="https://raw.githubusercontent.com/Cowlsly-Labs/cowlsly-labs-public-repository-template/02a22cec35154fa4c033c3008b0e090cea65b01c/assets/branding/animations/cowlsly-labs-beach-trio.gif" width="540" alt="Cowlsly Labs: Marla, Ussylia and Sascha on the beach" /></p>
<!-- /cowlsly-labs-animated-banner -->

<p align="center">
  <img src="brand/logos/full/circle.png" width="180" alt="Cowlsly Labs">
</p>

# Everloom Universal

The vendor-neutral durable work protocol for long, multi-step tasks, so an interrupted run can always be resumed by someone else.

**Status:** beta · **Version:** 0.1.0 · **Updated:** 2026-12-08

## What it is

A small set of files and rules — task ledger, checkpoints, verification, recovery and handoff — that keeps verified progress across AI runs and prevents repeated rediscovery. GitHub Copilot is supported as a bounded implementation worker; Everloom stays the orchestration, continuity and verification layer.

It is not an agent runtime, a model or an automation service: it supplies structure and resumable state, not execution.

## Quick start

Copy `EVERLOOM.md`, `.everloom/`, `AGENTS.md` (or `templates/AGENTS.md`), and `.github/copilot-instructions.md` into the target repository, then edit `.everloom/task.yml`.

```bash
git clone https://github.com/Cowlsly/everloom-universal.git
cd everloom-universal
python3 scripts/validate_everloom.py
```

Then give the orchestrating agent: *read `EVERLOOM.md`, `.everloom/task.yml` and `.everloom/RESUME.md`, follow Everloom strictly, and leave a self-contained resume packet.*

## Project structure

```text
runtime/        durable execution helpers
adapters/       per-work-type guidance (code, research, docs, security, copilot)
templates/      AGENTS.md and WORKER_TASK.md to copy into projects
examples/       example task file and worker task
schemas/        task schema
docs/           verification contract, handoff and Copilot integration
scripts/        validate_everloom.py
brand/logos/    21 canonical Cowlsly Labs logo files (see BRAND-NOTES.md)
```

## Security and permissions

- **Data:** Task ledgers, checkpoints and resume notes in the repository it is used on.
- **Permissions:** None of its own; it grants no authority and does not bypass a repository's rules.
- **Secrets:** Never committed. Ledgers must not record tokens, keys or personal data.
- **Reporting a vulnerability:** Open a private security advisory on this repository.

## Licence

Apache License 2.0 — see [LICENSE](LICENSE).

---

©2026 Cowlsly Labs.
