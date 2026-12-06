import copy
import unittest

from runtime.carousel_package_gate import validate_package


def package_fixture():
    slides = [
        {"order": 1, "role": "hook", "text": "NÃO É SÓ MEDO", "asset": "s1.png", "asset_state": "REPO_CANONICAL_HASHED", "background_relation": "contextualizes"},
        {"order": 2, "role": "problem", "text": "Problema", "asset": "s2.png", "asset_state": "REPO_CANONICAL_HASHED", "background_relation": "explains"},
        {"order": 3, "role": "development", "text": "Desenvolvimento", "asset": "s3.png", "asset_state": "REPO_CANONICAL_HASHED", "background_relation": "reinforces"},
        {"order": 4, "role": "cta", "text": "Salve este post.", "asset": "s4.png", "asset_state": "REPO_CANONICAL_HASHED", "background_relation": "contextualizes"},
    ]
    return {
        "project": "VACINA01", "format": "carousel",
        "brand": "Dra. Larissa Pavan Benato | Vacinação Domiciliar",
        "visual_direction": "ROSE_EDITORIAL", "dimensions": {"width": 1080, "height": 1350},
        "slides": slides, "status": "DRAFT",
        "publication": {"allowed": False}, "approvals": {"publication": "BLOCKED"},
        "skills": {"hallmark": "PINNED_NOT_EXECUTED", "impeccable": "ADAPTED_REFERENCE_NOT_EXECUTED", "taste": "PINNED_NOT_EXECUTED", "browser_qa": "NOT_EXECUTED"},
        "agents": {"required_review": ["ART-05", "VET-07", "QA-09"], "llm_subagents_executed": []},
    }


class CarouselPackageGateTests(unittest.TestCase):
    def test_valid_contract_passes_without_publication(self):
        result = validate_package(package_fixture())
        self.assertEqual(result["status"], "PASS")
        self.assertFalse(result["publication_allowed"])

    def test_library_only_asset_is_blocked_until_repo_sync(self):
        package = package_fixture()
        package["slides"][1]["asset_state"] = "CONFIRMED_LIBRARY_NOT_IN_REPO"
        result = validate_package(package)
        self.assertEqual(result["status"], "BLOCKED_ASSET_SYNC")
        self.assertTrue(any(item["code"] == "asset_not_canonical" for item in result["errors"]))

    def test_missing_cta_copy_is_blocked(self):
        package = package_fixture()
        package["slides"][-1]["text"] = None
        result = validate_package(package)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertTrue(any(item["code"] == "cta_copy_missing" for item in result["errors"]))

    def test_wrong_brand_is_blocked(self):
        package = package_fixture()
        package["brand"] = "Outra marca"
        result = validate_package(package)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertTrue(any(item["code"] == "brand_mismatch" for item in result["errors"]))


if __name__ == "__main__":
    unittest.main()
