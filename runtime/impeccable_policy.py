#!/usr/bin/env python3
"""Governed applicability check for the optional Impeccable adapter."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
POLICY_PATH = ROOT / "config" / "impeccable_policy.json"


def load_policy() -> dict[str, Any]:
    return json.loads(POLICY_PATH.read_text(encoding="utf-8"))


def assess_target(target_kind: str, execution_receipt: dict[str, Any] | None = None) -> dict[str, Any]:
    policy = load_policy()
    adapter = policy["vacina_adapter"]
    raster_targets = set(adapter["social_raster_targets_reference_only"])
    ui_targets = set(adapter["supported_targets_for_optional_external_run"])
    receipt = execution_receipt if isinstance(execution_receipt, dict) else None

    if target_kind in raster_targets:
        return {
            "status": "REFERENCE_ONLY",
            "applicable": False,
            "executed": False,
            "claim_allowed": False,
            "target_kind": target_kind,
            "reason": "Impeccable is not treated as an official validator for VACINA social raster assets.",
        }

    if target_kind in ui_targets:
        valid_receipt = bool(receipt and receipt.get("tool") and receipt.get("target") == target_kind and receipt.get("result"))
        return {
            "status": "EXECUTED_WITH_RECEIPT" if valid_receipt else "OPTIONAL_NOT_EXECUTED",
            "applicable": True,
            "executed": valid_receipt,
            "claim_allowed": valid_receipt,
            "target_kind": target_kind,
            "reason": "A real tool receipt is required before claiming execution.",
        }

    return {
        "status": "NOT_APPLICABLE",
        "applicable": False,
        "executed": False,
        "claim_allowed": False,
        "target_kind": target_kind,
        "reason": "Target is outside the adapter scope.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Assess Impeccable applicability without executing it")
    parser.add_argument("target_kind")
    args = parser.parse_args()
    print(json.dumps(assess_target(args.target_kind), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
