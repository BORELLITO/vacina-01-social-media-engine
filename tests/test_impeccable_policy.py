import unittest

from runtime.impeccable_policy import assess_target, load_policy


class ImpeccablePolicyTests(unittest.TestCase):
    def test_social_raster_is_reference_only(self):
        result = assess_target("carousel_png")
        self.assertEqual(result["status"], "REFERENCE_ONLY")
        self.assertFalse(result["applicable"])
        self.assertFalse(result["claim_allowed"])

    def test_frontend_is_optional_without_receipt(self):
        result = assess_target("frontend_ui")
        self.assertEqual(result["status"], "OPTIONAL_NOT_EXECUTED")
        self.assertTrue(result["applicable"])
        self.assertFalse(result["executed"])
        self.assertFalse(result["claim_allowed"])

    def test_frontend_claim_requires_real_receipt_shape(self):
        result = assess_target("frontend_ui", {"tool": "impeccable", "target": "frontend_ui", "result": "PASS"})
        self.assertEqual(result["status"], "EXECUTED_WITH_RECEIPT")
        self.assertTrue(result["claim_allowed"])

    def test_wrong_receipt_target_does_not_authorize_claim(self):
        result = assess_target("frontend_ui", {"tool": "impeccable", "target": "carousel_png", "result": "PASS"})
        self.assertEqual(result["status"], "OPTIONAL_NOT_EXECUTED")
        self.assertFalse(result["claim_allowed"])

    def test_unknown_target_is_not_applicable(self):
        result = assess_target("clinical_validation")
        self.assertEqual(result["status"], "NOT_APPLICABLE")
        self.assertFalse(result["claim_allowed"])

    def test_policy_keeps_external_dependency_off(self):
        policy = load_policy()
        self.assertEqual(policy["status"], "REFERENCE_ADAPTED_NOT_EXECUTED")
        self.assertFalse(policy["vacina_adapter"]["load_by_default"])
        self.assertFalse(policy["vacina_adapter"]["external_dependency_installed"])
        self.assertTrue(policy["governance"]["technical_qa_is_not_aesthetic_approval"])


if __name__ == "__main__":
    unittest.main()
