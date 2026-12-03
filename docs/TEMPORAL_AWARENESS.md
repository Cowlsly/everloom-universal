# Temporal Awareness — Event Envelope (TAW-01)

## Status
IMPLEMENTED for schema + synthetic fixtures. Verification pending CI on this branch.

## Purpose
Provide a portable, versionable contract for events that carry clock provenance, session/task identity, progress evidence and uncertainty markers. This satisfies the P0 requirement to agree on the event envelope before durable timing implementation.

## Schema
`schemas/event.schema.json`

Required fields:
- event_id
- event_type (session_start | session_end | task_start | task_progress | task_complete | failure | checkpoint | interaction | unknown)
- timestamp_utc (ISO 8601)
- clock_source (system | monotonic | persisted | synthetic | unknown)
- session_id
- task_id (nullable)
- payload

Optional:
- timezone (IANA)
- monotonic_elapsed_ms
- progress_evidence
- uncertainty (none | clock_skew | restart | unknown)
- idempotency_key

## Synthetic fixtures
`fixtures/events/*.synthetic.json`

These are deliberately marked `clock_source: synthetic` so they never pretend to be live wall-clock observations.

## Validation
`scripts/validate_everloom.py` now validates all JSON fixtures under `fixtures/events/` against the event schema in addition to the existing task manifest checks.

## Next
TAW-02: durable session/task timing, deadline calculations, restart/clock-skew handling and retry ledger. No production claims until that work is verified.
