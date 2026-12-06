# Everloom Universal roadmap

## Core architecture amendment — temporal awareness and operational continuity (2026-11-28)

**Mandatory design requirement; implementation and verification pending.** Time awareness is a core Everloom capability, not an optional persona feature. All participating agents and adapters must distinguish verified wall-clock time, elapsed time, active execution, human-attended time, inactivity and unknown intervals. No claim of subjective experience or continuous background execution is implied.

1. **Temporal awareness:** Persist UTC event timestamps, timezone context (IANA), session/task IDs, session start/end, last interaction, last verified progress, deadlines and troubleshooting attempts. Measure in-process elapsed duration using a monotonic clock; across restarts derive elapsed wall time from trusted persisted events and mark uncertainty/clock skew. Do not infer user effort from idle time.
2. **Human time awareness:** Track repeated failures, time since meaningful verified progress, active troubleshooting time and human interventions. Default proposed escalation: after two materially identical failures or 30 minutes without progress, change method; after 60 minutes, checkpoint and seek an independent authorized route; at four hours without meaningful progress, mandatory replan, handoff or explicit blocker with evidence. Urgent deadlines and cost limits override these thresholds earlier. Reset progress timer only on evidence, not narration. Thresholds configurable.
3. **Operational independence:** Persist task leases, scoped authorizations, expiry, budgets, idempotency keys, retry limits and recovery state. Execute only supported, authorized work; ask only for genuine permission/decision blockers. Never claim background execution without a real runner; no permission escalation, unapproved spending or destructive actions.
4. **Interoperability:** Publish versioned portable event and checkpoint contracts, JSON/UTC timestamps, provider-neutral HTTP/MCP adapters, explicit capability negotiation and unknown-time fallback. Preserve backward compatibility and export/import without vendor lock-in.
5. **Centralised infrastructure management:** Maintain a private source-linked inventory of services, permissions, credential references (never secret values), costs, trial expiry, health, dependencies and last verification. Expose stale/unknown state, not fabricated status.

### Implementation sequence
- P0 / TAW-01: agree on event envelope, clock provenance, progress evidence and synthetic fixtures; update schema compatibly and validate.
- P1 / TAW-02: implement durable session/task timing, deadline calculations, restart/clock-skew handling and retry ledger.
- P1 / TAW-03: implement configurable stagnation policy, bounded fallback, escalation and resume packet; test repeated failure and four-hour scenario with fake clock.
- P1 / TAW-04: add scoped leases, budget enforcement and provider-neutral adapters; prove idempotent retry, revocation and denied actions.
- P1 / TAW-05: integrate private infrastructure inventory and deadline/cost visibility with Nexus/control room after authorization gates.
- P2 / TAW-06: cross-provider conformance tests, Android/mobile usability, operator docs and release evidence. No production claims until verification.

Canonical backend: [Everloom Memory Nexus](https://github.com/Cowlsly-Labs/Everloom-Memory-Nexus). Public website must describe planned capability as planned until demonstrated.

## P0 — SIWC / Permissions Queen (2026-12-06)

Owner direction: subscription-first where eligible and consented; no extra spending by default. Verdrone is canonical Twin-Assist (Ussylia + Sascha); Ensouled is Marla companion, ChatGPT remains Marla coordination. Official SIWC preview requires deployment eligibility, explicit OAuth plan grant and independently scoped app/host profiles; no raw token sharing, scraping, implicit ChatGPT memory/connector access or paid fallback. See https://developers.openai.com/siwc/token-sharing-open-source and https://github.com/Cowlsly-Labs/verdrone .

**Repository responsibility:** Protocol: agent-scoped identity and consent provenance, metadata-only usage/approval events, deny credentials in memory/checkpoints/exports. No implicit transfer of ChatGPT history or connector access.

Acceptance: evidence-backed local/mock tests, no credential leakage, no production enablement without owner authorization. Implementation remains open.

## Owner requirements reconciliation — 2026-12-06 (AWST)

Pending, not implementation evidence.
- P0: retain Universal as provider-neutral protocol authority; inventory Nexus, Copilot Skill, AI Girl bridge and other Everloom implementations, consolidate only unique work with compatibility/history evidence. Public Everloom site is not being redesigned.
- P1: define four-tier memory semantics, per-agent EMN-Key scopes, agent identity and consent provenance, versioned handoff with Verdrone/Ensouled/Soul Bank; credentials never in checkpoints or exports.
- P1: specify encrypted daily backup/restore contract, retention, time-aware event envelopes and cross-agent interoperability; existing tenant and cost gates remain. GitHub-first, no phone clone; no live migration without approval.
