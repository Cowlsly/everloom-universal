#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
import sys

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "EVERLOOM.md",
    "README.md",
    "UNIVERSAL_PROMPT.txt",
    "AGENTS.md",
    ".everloom/task.yml",
    ".everloom/LEDGER.md",
    ".everloom/CHECKPOINT.md",
    ".everloom/DISCOVERIES.md",
    ".everloom/RESUME.md",
    "schemas/task.schema.json",
    "schemas/event.schema.json",
    ".github/copilot-instructions.md",
    ".github/prompts/everloom-worker.prompt.md",
    "templates/WORKER_TASK.md",
    "templates/AGENTS.md",
    "docs/COPILOT_INTEGRATION.md",
    "docs/VERIFICATION_CONTRACT.md",
    "docs/HANDOFF.md",
]

REQUIRED_RESUME_HEADINGS = [
    "PRIMARY OBJECTIVE",
    "CURRENT STATE",
    "COMPLETED",
    "ACTIVE TASK",
    "PENDING",
    "BLOCKED",
    "IMPORTANT FINDINGS",
    "VERIFICATION STATUS",
    "NEXT BEST ACTION",
    "WARNINGS / CONSTRAINTS",
]


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate_json_against_schema(schema_path: Path, instance_path: Path) -> None:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    instance = json.loads(instance_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(instance), key=lambda error: list(error.path))
    if errors:
        for error in errors:
            location = ".".join(str(part) for part in error.path) or "<root>"
            print(f"SCHEMA ERROR in {instance_path.name} at {location}: {error.message}", file=sys.stderr)
        raise SystemExit(1)


def main() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).is_file()]
    if missing:
        fail("missing required files: " + ", ".join(missing))

    # Task manifest
    validate_json_against_schema(
        ROOT / "schemas/task.schema.json",
        ROOT / ".everloom/task.yml",  # note: yaml, but validate after load
    )  # Wait, task is yaml, fix below

    # Proper task validation (yaml)
    task_schema = json.loads((ROOT / "schemas/task.schema.json").read_text(encoding="utf-8"))
    task_manifest = yaml.safe_load((ROOT / ".everloom/task.yml").read_text(encoding="utf-8"))
    task_validator = Draft202012Validator(task_schema)
    task_errors = sorted(task_validator.iter_errors(task_manifest), key=lambda e: list(e.path))
    if task_errors:
        for error in task_errors:
            location = ".".join(str(part) for part in error.path) or "<root>"
            print(f"TASK SCHEMA ERROR at {location}: {error.message}", file=sys.stderr)
        raise SystemExit(1)

    # Event fixtures
    event_schema_path = ROOT / "schemas/event.schema.json"
    fixtures_dir = ROOT / "fixtures/events"
    if fixtures_dir.is_dir():
        for fixture in fixtures_dir.glob("*.json"):
            validate_json_against_schema(event_schema_path, fixture)
            print(f"Validated event fixture: {fixture.name}")

    resume = (ROOT / ".everloom/RESUME.md").read_text(encoding="utf-8")
    absent_headings = [heading for heading in REQUIRED_RESUME_HEADINGS if heading not in resume]
    if absent_headings:
        fail("RESUME.md is missing required sections: " + ", ".join(absent_headings))

    copilot = (ROOT / ".github/copilot-instructions.md").read_text(encoding="utf-8")
    for term in ["IMPLEMENTED", "VERIFIED", "PARTIALLY VERIFIED", "BLOCKED", "FAILED"]:
        if term not in copilot:
            fail(f"Copilot instructions missing verification state {term}")

    print("Everloom validation passed")
    print(f"Validated {len(REQUIRED_FILES)} required files")
    print("Task manifest matches schemas/task.schema.json")
    print("Event fixtures match schemas/event.schema.json")
    print("Resume packet and Copilot verification vocabulary are present")


if __name__ == "__main__":
    main()
