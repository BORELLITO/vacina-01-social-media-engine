#!/usr/bin/env python3
"""Gate determinístico para pacotes de carrossel do VACINA 01.

Valida contrato editorial, proveniência e travas de publicação. Não renderiza,
não chama LLM, não executa skills externas e não substitui validação clínica
ou aprovação humana.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

REQUIRED_ROLES = {"hook", "problem", "development", "cta"}
VALID_RELATIONS = {"explains", "reinforces", "contextualizes"}
REPO_ASSET_STATES = {"REPO_CANONICAL_HASHED", "REPO_CANONICAL_VERIFIED"}


def validate_package(package: dict[str, Any], repo_root: Path | None = None) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    warnings: list[str] = []

    if package.get("project") != "VACINA01":
        errors.append({"code": "wrong_project", "detail": "pacote fora do projeto VACINA01"})
    if package.get("format") != "carousel":
        errors.append({"code": "wrong_format", "detail": "formato precisa ser carousel"})
    if package.get("brand") != "Dra. Larissa Pavan Benato | Vacinação Domiciliar":
        errors.append({"code": "brand_mismatch", "detail": "marca não corresponde ao brand lock"})
    if package.get("visual_direction") != "ROSE_EDITORIAL":
        errors.append({"code": "visual_direction_mismatch", "detail": "direção visual fora do brand lock"})
    dimensions = package.get("dimensions", {})
    if dimensions.get("width") != 1080 or dimensions.get("height") != 1350:
        errors.append({"code": "wrong_dimensions", "detail": "carrossel precisa estar em 1080x1350"})

    slides = package.get("slides")
    if not isinstance(slides, list) or not 3 <= len(slides) <= 8:
        errors.append({"code": "slide_count", "detail": "carrossel precisa ter de 3 a 8 slides"})
        slides = []
    roles = {slide.get("role") for slide in slides if isinstance(slide, dict)}
    for role in sorted(REQUIRED_ROLES - roles):
        errors.append({"code": "missing_role", "detail": f"papel narrativo ausente: {role}"})

    orders = [slide.get("order") for slide in slides if isinstance(slide, dict)]
    if orders != list(range(1, len(slides) + 1)):
        errors.append({"code": "slide_order", "detail": "ordem dos slides precisa ser sequencial"})

    for slide in slides:
        if not isinstance(slide, dict):
            errors.append({"code": "invalid_slide", "detail": "slide não é objeto"})
            continue
        order = str(slide.get("order", "?"))
        if slide.get("background_relation") not in VALID_RELATIONS:
            errors.append({"code": "background_relation", "detail": f"slide {order} sem relação semântica de background válida"})
        if slide.get("role") == "cta" and not isinstance(slide.get("text"), str):
            errors.append({"code": "cta_copy_missing", "detail": "CTA canônico ainda não está registrado"})
        if slide.get("role") != "cta" and not isinstance(slide.get("text"), str):
            errors.append({"code": "slide_copy_missing", "detail": f"texto ausente no slide {order}"})
        asset_state = slide.get("asset_state")
        if asset_state not in REPO_ASSET_STATES:
            errors.append({"code": "asset_not_canonical", "detail": f"slide {order}: asset_state={asset_state or 'ausente'}"})
        if repo_root is not None and asset_state in REPO_ASSET_STATES:
            asset = slide.get("asset")
            if not isinstance(asset, str) or not (repo_root / asset).is_file():
                errors.append({"code": "repo_asset_missing", "detail": f"slide {order}: arquivo não encontrado no root informado"})

    publication = package.get("publication", {})
    if publication.get("allowed") is not False:
        errors.append({"code": "publication_default_not_blocked", "detail": "publicação deve começar bloqueada"})
    approvals = package.get("approvals", {})
    if approvals.get("publication") != "BLOCKED":
        errors.append({"code": "publication_approval_state", "detail": "aprovação de publicação precisa estar BLOCKED"})

    skills = package.get("skills", {})
    for name in ("hallmark", "impeccable", "taste", "browser_qa"):
        if not skills.get(name):
            errors.append({"code": "skill_state_missing", "detail": f"estado da skill ausente: {name}"})
    agents = package.get("agents", {})
    if not agents.get("required_review"):
        errors.append({"code": "agent_review_missing", "detail": "revisores obrigatórios não registrados"})
    if agents.get("llm_subagents_executed") != []:
        errors.append({"code": "unproven_agent_execution", "detail": "execução de subagentes não possui receipt verificável"})

    if package.get("status") == "APPROVED_HUMAN_NOT_PUBLISHED":
        warnings.append("aprovação humana declarada na conversa; receipt nominal ainda não está no repositório")
    result_status = "PASS" if not errors else "BLOCKED"
    if any(item["code"] == "asset_not_canonical" for item in errors):
        result_status = "BLOCKED_ASSET_SYNC"
    return {
        "status": result_status,
        "content_id": package.get("content_id"),
        "errors": errors,
        "warnings": warnings,
        "publication_allowed": False,
        "external_side_effects": {"publish": False, "schedule": False, "contact": False, "spend": False},
        "claim_limits": [
            "skills pinadas não provam execução",
            "gates técnicos não provam qualidade estética ou clínica",
            "Library IDs não provam upload no GitHub",
            "aprovação em conversa não equivale a aprovação de publicação"
        ]
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a VACINA 01 carousel package")
    parser.add_argument("package", type=Path)
    parser.add_argument("--repo-root", type=Path)
    args = parser.parse_args()
    package = json.loads(args.package.read_text(encoding="utf-8"))
    result = validate_package(package, args.repo_root)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
