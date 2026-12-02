import json
import unittest

from runtime.context_manifest import build
from scripts.governance_audit import audit


class GovernanceTests(unittest.TestCase):
    def test_governance_is_not_blocked(self):
        result = audit()
        self.assertNotEqual(result["status"], "BLOCKED", result)

    def test_status_profile_is_small_and_ready(self):
        result = build("STATUS")
        self.assertEqual(result["status"], "READY")
        self.assertLessEqual(len(result["files"]), 5)

    def test_memory_truth_is_conservative(self):
        with open("config/memory_protocol.json", encoding="utf-8") as handle:
            data = json.load(handle)
        self.assertEqual(
            data["automation_truth"]["memory_write_back_to_library_or_sheets"],
            "NOT_CONNECTED_IN_REPOSITORY",
        )


if __name__ == "__main__":
    unittest.main()
