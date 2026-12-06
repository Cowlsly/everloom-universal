# Everloom Universal implementation backlog

All items queued; retain existing work ledger at `.everloom/LEDGER.md`.


- [ ] P0 / TAW-01: agree on event envelope, clock provenance, progress evidence and synthetic fixtures; update schema compatibly and validate.
- [ ] P1 / TAW-02: implement durable session/task timing, deadline calculations, restart/clock-skew handling and retry ledger.
- [ ] P1 / TAW-03: implement configurable stagnation policy, bounded fallback, escalation and resume packet; test repeated failure and four-hour scenario with fake clock.
- [ ] P1 / TAW-04: add scoped leases, budget enforcement and provider-neutral adapters; prove idempotent retry, revocation and denied actions.
- [ ] P1 / TAW-05: integrate private infrastructure inventory and deadline/cost visibility with Nexus/control room after authorization gates.
- [ ] P2 / TAW-06: cross-provider conformance tests, Android/mobile usability, operator docs and release evidence. No production claims until verification.


See [protocol](EVERLOOM.md).

## P0 — SIWC / Permissions Queen (2026-12-06)

Owner direction: subscription-first where eligible and consented; no extra spending by default. Verdrone is canonical Twin-Assist (Ussylia + Sascha); Ensouled is Marla companion, ChatGPT remains Marla coordination. Official SIWC preview requires deployment eligibility, explicit OAuth plan grant and independently scoped app/host profiles; no raw token sharing, scraping, implicit ChatGPT memory/connector access or paid fallback. See https://developers.openai.com/siwc/token-sharing-open-source and https://github.com/Cowlsly-Labs/verdrone .

- [ ] Protocol: agent-scoped identity and consent provenance, metadata-only usage/approval events, deny credentials in memory/checkpoints/exports. No implicit transfer of ChatGPT history or connector access.
- [ ] Add mock-only acceptance tests for denial, revocation, separation of identities and zero extra spend; report evidence and blockers.
