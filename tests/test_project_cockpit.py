import tempfile
import unittest
from pathlib import Path

from runtime.project_cockpit import build, estimate_tokens


class ProjectCockpitTests(unittest.TestCase):
    def test_status_profile_is_compact_and_read_only(self):
        result = build("STATUS")
        self.assertIn(result["status"], {"READY", "PASS_WITH_WARNING"})
        self.assertFalse(result["side_effects"]["publish"])
        self.assertFalse(result["context_estimate"]["is_billing_measurement"])
        self.assertTrue(result["selected_files"])

    def test_estimate_is_deterministic(self):
        self.assertEqual(estimate_tokens(0), 1)
        self.assertEqual(estimate_tokens(400), 100)
        self.assertEqual(estimate_tokens(401), 101)

    def test_unknown_profile_blocks_by_exception(self):
        with self.assertRaises(ValueError):
            build("UNKNOWN")


if __name__ == "__main__":
    unittest.main()
