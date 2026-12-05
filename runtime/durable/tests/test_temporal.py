import unittest
from datetime import datetime, timezone
from src.core.temporal import TemporalTracker, EventEnvelope


class TestTemporal(unittest.TestCase):
    def test_event_envelope_roundtrip(self):
        tracker = TemporalTracker("sess-test-001")
        env = tracker.record_event("session_start", evidence="test fixture")
        d = env.to_dict()
        self.assertEqual(d["session_id"], "sess-test-001")
        self.assertEqual(d["event_type"], "session_start")
        self.assertIn("wall_utc", d)
        self.assertIsInstance(d["monotonic_ns"], int)

    def test_progress_tracking(self):
        tracker = TemporalTracker("sess-test-002")
        self.assertIsNone(tracker.last_verified_progress)
        tracker.record_event("verified_progress", task_id="TAW-01", evidence="schema validated")
        self.assertIsNotNone(tracker.last_verified_progress)
        self.assertIsInstance(tracker.time_since_progress_ms(), float)

    def test_monotonic_elapsed(self):
        tracker = TemporalTracker("sess-test-003")
        elapsed = tracker.elapsed_monotonic_ms()
        self.assertGreaterEqual(elapsed, 0)


if __name__ == "__main__":
    unittest.main()
