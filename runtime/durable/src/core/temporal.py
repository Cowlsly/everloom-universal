"""Temporal awareness primitives for Everloom (TAW-01 foundation).

Distinguishes verified wall-clock time, monotonic elapsed, and uncertainty.
No claim of continuous background execution.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional
import time


@dataclass(frozen=True)
class EventEnvelope:
    """Versioned portable event with clock provenance."""
    event_id: str
    event_type: str
    session_id: str
    task_id: Optional[str]
    wall_utc: datetime
    monotonic_ns: int
    timezone: str = "UTC"
    clock_skew_ms: Optional[int] = None
    evidence: Optional[str] = None
    metadata: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "event_id": self.event_id,
            "event_type": self.event_type,
            "session_id": self.session_id,
            "task_id": self.task_id,
            "wall_utc": self.wall_utc.isoformat(),
            "monotonic_ns": self.monotonic_ns,
            "timezone": self.timezone,
            "clock_skew_ms": self.clock_skew_ms,
            "evidence": self.evidence,
            "metadata": self.metadata,
        }


class TemporalTracker:
    """Tracks session timing with monotonic clock and restart handling."""

    def __init__(self, session_id: str):
        self.session_id = session_id
        self.start_wall = datetime.now(timezone.utc)
        self.start_mono = time.monotonic_ns()
        self.last_verified_progress: Optional[datetime] = None
        self.events: list[EventEnvelope] = []

    def record_event(
        self,
        event_type: str,
        task_id: Optional[str] = None,
        evidence: Optional[str] = None,
        metadata: Optional[dict] = None,
    ) -> EventEnvelope:
        now_wall = datetime.now(timezone.utc)
        now_mono = time.monotonic_ns()
        env = EventEnvelope(
            event_id=f"{self.session_id}-{len(self.events)+1}",
            event_type=event_type,
            session_id=self.session_id,
            task_id=task_id,
            wall_utc=now_wall,
            monotonic_ns=now_mono,
            evidence=evidence,
            metadata=metadata or {},
        )
        self.events.append(env)
        if event_type == "verified_progress":
            self.last_verified_progress = now_wall
        return env

    def elapsed_monotonic_ms(self) -> float:
        return (time.monotonic_ns() - self.start_mono) / 1_000_000

    def time_since_progress_ms(self) -> Optional[float]:
        if not self.last_verified_progress:
            return None
        delta = datetime.now(timezone.utc) - self.last_verified_progress
        return delta.total_seconds() * 1000
