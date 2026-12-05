import json
import tempfile
import unittest
from pathlib import Path

from src.orq import check, editorial_result


class OrqEditorialBridgeTests(unittest.TestCase):
    def test_valid_brief_flows_through_orq_gate(self):
        job = {"id": "test-job", "estado": "DISCOVERY"}
        brief = {
            "piece_id": "test-carousel",
            "format": "carousel",
            "objective": "trust",
            "brand": {"visual_direction": "ROSE_EDITORIAL"},
            "content": {"audience": "tutores", "hook": "Não é só medo", "problem": "barulho altera reações", "development": "prepare o ambiente", "cta": "salve"},
            "claims": [],
            "visual_blocks": [{"text_anchor": "Não é só medo", "semantic_role": "ambiente seguro", "background_relation": "contextualizes"}],
            "slides": [{"role": "hook", "copy": "Não é só medo"}, {"role": "problem", "copy": "O barulho pode assustar"}, {"role": "development", "copy": "Prepare o ambiente"}, {"role": "cta", "copy": "Salve"}],
            "cta": {"mode": "save_share"},
            "publication": {"publish": False, "schedule": False, "external_contact": False},
            "approval": {"human_final": False},
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "brief.json"
            path.write_text(json.dumps(brief, ensure_ascii=False), encoding="utf-8")
            editorial = editorial_result(path)
        self.assertEqual(editorial["status"], "PASS", editorial)
        self.assertEqual(check(job, "DISCOVERY", editorial), [])

    def test_blocked_brief_blocks_orq_gate(self):
        job = {"id": "test-job", "estado": "DISCOVERY"}
        editorial = {"status": "BLOCKED", "errors": [{"code": "BRAND_LOCK_MISSING"}]}
        errors = check(job, "DISCOVERY", editorial)
        self.assertTrue(any("contrato editorial bloqueado" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
