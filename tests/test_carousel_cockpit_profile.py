import json
import unittest
from pathlib import Path

from runtime.project_cockpit import build

ROOT = Path(__file__).resolve().parents[1]


class CarouselCockpitProfileTests(unittest.TestCase):
    def test_carousel_profile_is_selectable_and_budgeted(self):
        context = json.loads((ROOT / "config" / "context_profiles.json").read_text(encoding="utf-8"))
        policy = json.loads((ROOT / "config" / "token_economy.json").read_text(encoding="utf-8"))
        self.assertIn("CARROSSEL", context["profiles"])
        self.assertEqual(context["profiles"]["CARROSSEL"][-1], "jobs/CARROSSEL_FOGOS_REVEILLON_V1.json")
        self.assertEqual(policy["profiles"]["CARROSSEL"]["budget_tokens_estimate"], 8500)

    def test_carousel_cockpit_emits_hash_receipt_without_side_effects(self):
        result = build("CARROSSEL", ROOT)
        self.assertEqual(result["mode"], "CARROSSEL")
        self.assertEqual(result["status"], "READY")
        self.assertTrue(result["selected_files"])
        self.assertFalse(result["context_estimate"]["is_billing_measurement"])
        self.assertEqual(result["side_effects"], {"publish": False, "schedule": False, "external_contact": False, "spend": False})


if __name__ == "__main__":
    unittest.main()
