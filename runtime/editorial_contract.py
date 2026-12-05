#!/usr/bin/env python3
"""Deterministic contract validator for VACINA 01 editorial briefs."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CONTRACT_PATH = ROOT / "config" / "editorial_intelligence.json"
DEFAULTS = {
    "formats": {"carousel", "reel", "post", "story"},
    "objectives": {"authority", "trust", "relationship", "conversion", "awareness"},
    "claim_types": {"fact", "hypothesis", "clinical_claim"},
    "background_relations": {"explains", "reinforces", "contextualizes"},
    "required_roles": {"hook", "problem", "development", "cta"},
}


def load_contract() -> dict[str, Any]:
    return json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))


def _settings() -> dict[str, Any]:
    contract = load_contract()
    validation = contract.get("validation", {})
    carousel = contract.get("modules", {}).get("carousel_architecture", {})
    reel = contract.get("modules", {}).get("reel_architecture", {})
    governance = contract.get("governance", {})
    return {
        "contract": contract,
        "formats": set(validation.get("formats", DEFAULTS["formats"])),
        "objectives": set(validation.get("objectives", DEFAULTS["objectives"])),
        "claim_types": set(validation.get("claim_types", DEFAULTS["claim_types"])),
        "background_relations": set(carousel.get("background_relations", DEFAULTS["background_relations"])),
        "required_roles": set(carousel.get("required_roles", DEFAULTS["required_roles"])),
        "min_slides": int(carousel.get("min_slides", 3)),
        "max_slides": int(carousel.get("max_slides", 8)),
        "max_hooks": int(reel.get("max_hooks_by_default", 3)),
        "visual_fields": tuple(carousel.get("required_visual_fields", ("text_anchor", "semantic_role", "background_relation"))),
        "brand": governance.get("brand", "Dra. Larissa Pavan Benato | Vacinação Domiciliar"),
        "visual_direction": governance.get("visual_direction", "ROSE_EDITORIAL"),
    }


def _error(errors: list[dict[str, str]], code: str, detail: str) -> None:
    errors.append({"code": code, "detail": detail})


def _is_nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_brief(brief: dict[str, Any], mode: str = "production") -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []
    checks: dict[str, bool] = {}
    try:
        settings = _settings()
    except (OSError, json.JSONDecodeError, TypeError, ValueError) as exc:
        return {"status": "BLOCKED", "publishable": False, "errors": [{"code": "CONTRACT_INVALID", "detail": f"cannot load editorial contract: {type(exc).__name__}"}], "warnings": [], "checks": {}}
    if not isinstance(brief, dict):
        return {"status": "BLOCKED", "publishable": False, "errors": [{"code": "BRIEF_INVALID", "detail": "brief must be a JSON object"}], "warnings": [], "checks": {}}
    brand = brief.get("brand", {})
    if not isinstance(brand, dict):
        brand = {}
    checks["identity"] = brand.get("visual_direction") == settings["visual_direction"]
    if not checks["identity"]:
        _error(errors, "BRAND_LOCK_MISSING", f"brand.visual_direction must be {settings['visual_direction']}")
    if not _is_nonempty(brief.get("piece_id")):
        _error(errors, "PIECE_ID_MISSING", "piece_id is required")
    content = brief.get("content", {})
    if not isinstance(content, dict):
        _error(errors, "CONTENT_INVALID", "content must be an object")
        content = {}
    for field in ("audience", "hook", "problem", "development", "cta"):
        if not _is_nonempty(content.get(field)):
            _error(errors, f"{field.upper()}_MISSING", f"content.{field} is required")
    objective = brief.get("objective")
    checks["objective"] = objective in settings["objectives"]
    if not checks["objective"]:
        _error(errors, "OBJECTIVE_INVALID", f"objective must be one of {sorted(settings['objectives'])}")
    format_name = brief.get("format")
    checks["format"] = format_name in settings["formats"]
    if not checks["format"]:
        _error(errors, "FORMAT_INVALID", f"format must be one of {sorted(settings['formats'])}")
    claims = brief.get("claims", [])
    if not isinstance(claims, list):
        _error(errors, "CLAIMS_INVALID", "claims must be a list")
        claims = []
    for index, claim in enumerate(claims):
        if not isinstance(claim, dict):
            _error(errors, "CLAIM_INVALID", f"claims[{index}] must be an object")
            continue
        claim_type = claim.get("classification")
        if claim_type not in settings["claim_types"]:
            _error(errors, "CLAIM_CLASSIFICATION_INVALID", f"claims[{index}] has an invalid classification")
        if not _is_nonempty(claim.get("text")):
            _error(errors, "CLAIM_TEXT_MISSING", f"claims[{index}].text is required")
        if not _is_nonempty(claim.get("source")) or not _is_nonempty(claim.get("observed_at")):
            _error(errors, "CLAIM_EVIDENCE_MISSING", f"claims[{index}] requires source and observed_at")
        if claim_type == "clinical_claim" and brief.get("clinical_validation") != "validated_by_larissa":
            _error(errors, "CLINICAL_VALIDATION_REQUIRED", "clinical claims require clinical_validation=validated_by_larissa")
    visual_blocks = brief.get("visual_blocks", [])
    if not isinstance(visual_blocks, list) or not visual_blocks:
        _error(errors, "SEMANTIC_VISUALS_MISSING", "at least one visual_blocks item is required")
        visual_blocks = []
    asset_ids: list[str] = []
    for index, block in enumerate(visual_blocks):
        if not isinstance(block, dict):
            _error(errors, "VISUAL_BLOCK_INVALID", f"visual_blocks[{index}] must be an object")
            continue
        for field in settings["visual_fields"]:
            if not _is_nonempty(block.get(field)):
                _error(errors, "VISUAL_FIELD_MISSING", f"visual_blocks[{index}].{field} is required")
        relation = block.get("background_relation")
        if relation not in settings["background_relations"]:
            _error(errors, "BACKGROUND_RELATION_INVALID", f"visual_blocks[{index}].background_relation has no allowed semantic relation")
        asset_id = block.get("asset_id")
        if isinstance(asset_id, str) and asset_id:
            asset_ids.append(asset_id)
    if len(asset_ids) != len(set(asset_ids)) and not brief.get("allow_asset_reuse", False):
        _error(errors, "REPEATED_ASSET_WITHOUT_JUSTIFICATION", "asset reuse requires allow_asset_reuse=true")
    if format_name == "carousel":
        slides = brief.get("slides", [])
        if not isinstance(slides, list) or not settings["min_slides"] <= len(slides) <= settings["max_slides"]:
            _error(errors, "CAROUSEL_LENGTH_INVALID", f"carousel must contain between {settings['min_slides']} and {settings['max_slides']} slides")
            slides = []
        roles = {slide.get("role") for slide in slides if isinstance(slide, dict)}
        if not settings["required_roles"].issubset(roles):
            _error(errors, "CAROUSEL_ROLES_MISSING", "carousel is missing one or more required narrative roles")
        for index, slide in enumerate(slides):
            if not isinstance(slide, dict) or not _is_nonempty(slide.get("copy")):
                _error(errors, "SLIDE_COPY_MISSING", f"slides[{index}].copy is required")
    if format_name == "reel":
        hooks = brief.get("hooks", [])
        if not isinstance(hooks, list) or not 1 <= len(hooks) <= settings["max_hooks"]:
            _error(errors, "REEL_HOOK_COUNT_INVALID", f"reel must contain between 1 and {settings['max_hooks']} hooks")
        scenes = brief.get("scenes", [])
        if not isinstance(scenes, list) or not scenes:
            _error(errors, "REEL_SCENES_MISSING", "reel requires at least one scene")
        else:
            for index, scene in enumerate(scenes):
                if not isinstance(scene, dict):
                    _error(errors, "SCENE_INVALID", f"scenes[{index}] must be an object")
                    continue
                for field in ("duration_s", "visual", "on_screen_text"):
                    if field not in scene or scene[field] in ("", None):
                        _error(errors, "SCENE_FIELD_MISSING", f"scenes[{index}].{field} is required")
        if brief.get("virality_guarantee") is True:
            _error(errors, "VIRALITY_PROMISE_FORBIDDEN", "virality guarantees are not allowed")
    cta = brief.get("cta", {})
    if not isinstance(cta, dict):
        _error(errors, "CTA_INVALID", "cta must be an object")
        cta = {}
    if cta.get("mode") == "keyword_comment" and cta.get("automation_enabled") is not True:
        _error(errors, "KEYWORD_CTA_WITHOUT_AUTOMATION", "keyword_comment CTA requires real automation evidence")
    publication = brief.get("publication", {})
    if not isinstance(publication, dict):
        publication = {}
    for field in ("publish", "schedule", "external_contact"):
        if publication.get(field) is True:
            _error(errors, "EXTERNAL_ACTION_FORBIDDEN", f"publication.{field} must remain false until separately authorized")
    if mode == "research" and not brief.get("evidence_receipt"):
        _error(errors, "RESEARCH_RECEIPT_MISSING", "research mode requires evidence_receipt")
    approval = brief.get("approval", {})
    publishable = not errors and isinstance(approval, dict) and approval.get("human_final") is True
    if not publishable:
        warnings.append({"code": "HUMAN_APPROVAL_PENDING", "detail": "technical validation does not equal human aesthetic, clinical or publication approval"})
    return {"schema_version": "1.0", "contract_schema_version": settings["contract"].get("schema_version"), "status": "BLOCKED" if errors else "PASS", "publishable": publishable, "mode": mode, "errors": errors, "warnings": warnings, "checks": checks, "limits": ["does not validate clinical truth", "does not validate visual beauty or raster quality", "does not validate consent or image rights", "does not publish, schedule or contact anyone"]}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a VACINA 01 editorial brief")
    parser.add_argument("brief", type=Path)
    parser.add_argument("--mode", choices=["draft", "research", "production"], default="production")
    args = parser.parse_args()
    result = validate_brief(json.loads(args.brief.read_text(encoding="utf-8")), args.mode)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
