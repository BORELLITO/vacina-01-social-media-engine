import unittest

from runtime.editorial_contract import validate_brief


def valid_carousel() -> dict:
    return {
        "piece_id": "fireworks-carousel-v1",
        "format": "carousel",
        "objective": "trust",
        "brand": {"visual_direction": "ROSE_EDITORIAL"},
        "content": {
            "audience": "tutores de cães e gatos",
            "hook": "Não é só medo",
            "problem": "fogos podem alterar o comportamento do pet",
            "development": "prepare o ambiente e observe a reação",
            "cta": "salve para consultar antes da virada",
        },
        "claims": [],
        "visual_blocks": [{"text_anchor": "Não é só medo", "semantic_role": "quiet home before fireworks", "background_relation": "contextualizes"}],
        "slides": [
            {"role": "hook", "copy": "Não é só medo"},
            {"role": "problem", "copy": "O barulho pode mudar a forma como ele reage"},
            {"role": "development", "copy": "Prepare o ambiente antes dos fogos"},
            {"role": "cta", "copy": "Salve para lembrar depois"},
        ],
        "cta": {"mode": "save_share", "target": "instagram"},
        "publication": {"publish": False, "schedule": False, "external_contact": False},
        "approval": {"human_final": False},
    }


class EditorialContractTests(unittest.TestCase):
    def test_valid_carousel_passes(self):
        result = validate_brief(valid_carousel())
        self.assertEqual(result["status"], "PASS", result)
        self.assertFalse(result["publishable"])

    def test_fixed_seven_is_not_required(self):
        brief = valid_carousel()
        result = validate_brief(brief)
        self.assertEqual(len(brief["slides"]), 4)
        self.assertEqual(result["status"], "PASS", result)

    def test_missing_semantic_background_blocks(self):
        brief = valid_carousel()
        brief["visual_blocks"][0]["background_relation"] = ""
        result = validate_brief(brief)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertTrue(any(item["code"] == "VISUAL_FIELD_MISSING" for item in result["errors"]))

    def test_clinical_claim_without_larissa_validation_blocks(self):
        brief = valid_carousel()
        brief["claims"] = [{"text": "claim requiring clinical review", "classification": "clinical_claim", "source": "official source", "observed_at": "2026-12-05"}]
        brief["clinical_validation"] = "pending"
        result = validate_brief(brief)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertTrue(any(item["code"] == "CLINICAL_VALIDATION_REQUIRED" for item in result["errors"]))

    def test_keyword_cta_without_automation_blocks(self):
        brief = valid_carousel()
        brief["cta"] = {"mode": "keyword_comment", "target": "whatsapp", "automation_enabled": False}
        result = validate_brief(brief)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertTrue(any(item["code"] == "KEYWORD_CTA_WITHOUT_AUTOMATION" for item in result["errors"]))

    def test_fact_without_source_and_date_blocks(self):
        brief = valid_carousel()
        brief["claims"] = [{"text": "fact without receipt", "classification": "fact", "source": "", "observed_at": ""}]
        result = validate_brief(brief)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertTrue(any(item["code"] == "CLAIM_EVIDENCE_MISSING" for item in result["errors"]))

    def test_reel_without_virality_promise_passes(self):
        brief = valid_carousel()
        brief["format"] = "reel"
        brief["hooks"] = ["Você vai viajar com seu pet?", "Antes de sair, confira isto"]
        brief["scenes"] = [{"duration_s": 2, "visual": "Larissa em plano médio", "on_screen_text": "Vai viajar?"}, {"duration_s": 8, "visual": "itens de viagem organizados", "on_screen_text": "Prepare antes"}]
        brief.pop("slides")
        result = validate_brief(brief)
        self.assertEqual(result["status"], "PASS", result)


if __name__ == "__main__":
    unittest.main()
