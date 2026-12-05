#!/usr/bin/env python3
"""Audit repository governance without claiming external integrations."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "CURRENT_ENGINE.md",
    "PROMPT_MESTRE_SOCIAL_MEDIA.md",
    "MOTOR_V4_1_ADDENDUM.md",
    "ENGINE_LOCK_V1_1.md",
    "QA_GATE_V1_1.md",
    "DESIGN_DIRECTION_LAYER_V1.md",
    "config/brand_lock.json",
    "config/agentes.json",
    "config/design_skills.json",
    "config/decisao_atual.json",
    "config/memory_protocol.json",
    "config/context_profiles.json",
    "runtime/context_manifest.py",
]

DUPLICATE_GROUPS = [
    ["agentes.json", "config/agentes.json"],
    ["brand_lock.json", "config/brand_lock.json"],
    ["decisao_atual.json", "config/decisao_atual.json"],
    ["decisoes.json", "config/decisoes.json"],
    ["dispatch.py", "runtime/dispatch.py"],
    ["visual_qa.py", "runtime/visual_qa.py"],
    ["quality_gate.py", "src/quality_gate.py"],
    ["orq.py", "src/orq.py"],
    ["R05_MAVIE_REBOOT.json", "jobs/R05_MAVIE_REBOOT.json"],
]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_branch() -> str | None:
    try:
        return subprocess.check_output(
            ["git", "branch", "--show-current"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
        ).strip() or None
    except (OSError, subprocess.CalledProcessError):
        return None


def audit() -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            errors.append({"code": "FILE_MISSING", "path": relative})

    def load(relative: str) -> dict[str, Any]:
        return json.loads((ROOT / relative).read_text(encoding="utf-8"))

    try:
        agents = load("config/agentes.json")
        expected_ids = {"ORQ-00", "MEM-01", "SCOUT-02", "BIZ-03", "SCRIPT-04", "ART-05", "EDIT-06", "VET-07", "FIN-08", "QA-09", "GROW-10"}
        actual_ids = {item.get("id") for item in agents.get("agentes", [])}
        if actual_ids != expected_ids:
            errors.append({"code": "AGENT_REGISTRY_DRIFT", "detail": "agent IDs differ from the approved registry"})
        if any(item.get("execucao_automatica") == "SIM" for item in agents.get("agentes", [])):
            errors.append({"code": "UNPROVEN_AUTOMATION", "detail": "an agent is marked as automatic without runtime proof"})
    except (OSError, json.JSONDecodeError, AttributeError) as exc:
        errors.append({"code": "AGENT_REGISTRY_INVALID", "detail": str(exc)})

    try:
        design = load("config/design_skills.json")
        if design.get("browser_requirements", {}).get("status") != "NAO_EXECUTADO_NESTA_INTEGRACAO":
            warnings.append({"code": "BROWSER_STATUS_CHANGED", "detail": "browser QA status requires an observable receipt"})
    except (OSError, json.JSONDecodeError, AttributeError) as exc:
        errors.append({"code": "DESIGN_CONFIG_INVALID", "detail": str(exc)})

    try:
        memory = load("config/memory_protocol.json")
        truth = memory.get("automation_truth", {})
        if truth.get("memory_write_back_to_library_or_sheets") != "NOT_CONNECTED_IN_REPOSITORY":
            errors.append({"code": "SYNC_OVERCLAIM", "detail": "external memory sync is not explicitly marked as disconnected"})
        if truth.get("llm_subagents") != "PROFILES_ONLY_UNLESS_RUNTIME_EVIDENCE_EXISTS":
            errors.append({"code": "SUBAGENT_OVERCLAIM", "detail": "LLM subagent status is not conservatively declared"})
    except (OSError, json.JSONDecodeError, AttributeError) as exc:
        errors.append({"code": "MEMORY_PROTOCOL_INVALID", "detail": str(exc)})

    try:
        brand = load("config/brand_lock.json")
        for key in ("paleta_conceitual", "fontes_definitivas", "logo_original_isolado"):
            if key not in brand:
                errors.append({"code": "BRAND_LOCK_INCOMPLETE", "detail": f"missing key: {key}"})
        if brand.get("hex_definitivos") is None:
            warnings.append({"code": "BRAND_HEX_PENDING", "detail": "definitive hex values are not validated"})
        if brand.get("fontes_definitivas") is None:
            warnings.append({"code": "BRAND_FONTS_PENDING", "detail": "definitive font pairing is not validated"})
        if brand.get("logo_original_isolado") is not True:
            warnings.append({"code": "LOGO_REFERENCE_PENDING", "detail": "isolated canonical logo reference is not validated"})
    except (OSError, json.JSONDecodeError, AttributeError) as exc:
        errors.append({"code": "BRAND_LOCK_INVALID", "detail": str(exc)})

    try:
        decisions = load("config/decisao_atual.json")
        restrictions = decisions.get("restricoes", {})
        if restrictions.get("aprovacao_final_publicacao") is not False or restrictions.get("autoriza_publicar") is not False:
            errors.append({"code": "PUBLICATION_GATE_UNSAFE", "detail": "final publication must remain false until human approval"})
        if decisions.get("master_sha256") is None:
            warnings.append({"code": "MASTER_HASH_PENDING", "detail": "current approved master has no recorded SHA-256"})
    except (OSError, json.JSONDecodeError, AttributeError) as exc:
        errors.append({"code": "DECISION_STATE_INVALID", "detail": str(exc)})

    lock_text = (ROOT / "ENGINE_LOCK_V1_1.md").read_text(encoding="utf-8") if (ROOT / "ENGINE_LOCK_V1_1.md").is_file() else ""
    if "API/conector GitHub retornou 404" in lock_text:
        errors.append({"code": "STALE_GITHUB_ASSERTION", "detail": "historical 404 assertion conflicts with current verified read"})

    for group in DUPLICATE_GROUPS:
        existing = [ROOT / relative for relative in group if (ROOT / relative).is_file()]
        hashes = {digest(path) for path in existing}
        if len(hashes) > 1:
            errors.append({"code": "DUPLICATE_DRIFT", "detail": ", ".join(group)})

    branch = git_branch()
    if branch and branch != "main":
        warnings.append({"code": "NON_MAIN_BRANCH", "detail": branch})

    return {
        "schema_version": "1.0",
        "status": "BLOCKED" if errors else ("PASS_WITH_WARNINGS" if warnings else "PASS"),
        "branch": branch,
        "errors": errors,
        "warnings": warnings,
        "claims_not_made": [
            "skills installed or executed",
            "automatic Library or Sheets write-back",
            "active LLM subagents",
            "aesthetic, clinical or publication approval",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if result["status"] != "BLOCKED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
