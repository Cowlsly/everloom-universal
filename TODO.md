# Everloom Universal implementation backlog

All items queued; retain existing work ledger at `.everloom/LEDGER.md`.


- [x] P0 / TAW-01: agree on event envelope, clock provenance, progress evidence and synthetic fixtures; update schema compatibly and validate. (schema + fixtures + validator extension on branch everloom/taw-01-event-envelope; CI verification pending)
- [ ] P1 / TAW-02: implement durable session/task timing, deadline calculations, restart/clock-skew handling and retry ledger.
- [ ] P1 / TAW-03: implement configurable stagnation policy, bounded fallback, escalation and resume packet; test repeated failure and four-hour scenario with fake clock.
- [ ] P1 / TAW-04: add scoped leases, budget enforcement and provider-neutral adapters; prove idempotent retry, revocation and denied actions.
- [ ] P1 / TAW-05: integrate private infrastructure inventory and deadline/cost visibility with Nexus/control room after authorization gates.
- [ ] P2 / TAW-06: cross-provider conformance tests, Android/mobile usability, operator docs and release evidence. No production claims until verification.


See [protocol](EVERLOOM.md) and [docs/TEMPORAL_AWARENESS.md](docs/TEMPORAL_AWARENESS.md).