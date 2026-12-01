#!/usr/bin/env python3
"""Validate event envelope schema and synthetic fixtures."""
from __future__ import annotations

import json
from pathlib import Path
import sys

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "event_envelope.schema.json"
FIXTURES_PATH = ROOT / "examples" / "synthetic_time_aware_fixtures.json"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    if not SCHEMA_PATH.is_file():
        fail(f"missing schema: {SCHEMA_PATH}")
    if not FIXTURES_PATH.is_file():
        fail(f"missing fixtures: {FIXTURES_PATH}")

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    fixtures = json.loads(FIXTURES_PATH.read_text(encoding="utf-8"))

    if not isinstance(fixtures, list) or len(fixtures) < 1:
        fail("fixtures must be a non-empty list")

    validator = Draft202012Validator(schema)
    errors_found = 0
    for i, fixture in enumerate(fixtures):
        errors = sorted(validator.iter_errors(fixture), key=lambda e: list(e.path))
        if errors:
            errors_found += len(errors)
            print(f"FIXTURE {i} ({fixture.get('event_id', '?')}) errors:", file=sys.stderr)
            for error in errors:
                location = ".".join(str(part) for part in error.path) or "<root>"
                print(f"  {location}: {error.message}", file=sys.stderr)

    if errors_found:
        fail(f"{errors_found} schema errors in fixtures")

    print("Event envelope validation passed")
    print(f"Schema: {SCHEMA_PATH.name}")
    print(f"Fixtures validated: {len(fixtures)}")
    print("All synthetic time-aware events match schema")


if __name__ == "__main__":
    main()
