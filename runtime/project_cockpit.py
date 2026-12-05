#!/usr/bin/env python3
"""Compact status cockpit and context-budget receipt for VACINA 01.

Deterministic, local and read-only by default. It does not call models, sync
Library/Sheets, publish, schedule or contact anyone.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PROFILE_PATH = ROOT / "config" / "context_profiles.json"
TOKEN_POLICY_PATH = ROOT / "config" / "token_economy.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def estimate_tokens(byte_count: int) -> int:
    """Rough context-size estimate only; not model billing or usage telemetry."""
    return max(1, (byte_count + 3) // 4)


def build(mode: str = "STATUS", root: Path = ROOT) -> dict[str, Any]:
    profiles = _load(root / "config" / "context_profiles.json")
    policy = _load(root / "config" / "token_economy.json")
    if mode not in profiles.get("profiles", {}):
        raise ValueError(f"unknown context profile: {mode}")
    selected = profiles["profiles"][mode]
    files: list[dict[str, Any]] = []
    missing: list[str] = []
    total_bytes = 0
    for relative in selected:
        path = root / relative
        if not path.is_file():
            missing.append(relative)
            continue
        size = path.stat().st_size
        total_bytes += size
        files.append({"path": relative, "bytes": size, "sha256": sha256(path)})
    budget = policy.get("profiles", {}).get(mode, {}).get("budget_tokens_estimate")
    estimated = estimate_tokens(total_bytes)
    warnings: list[str] = []
    if budget is not None and estimated > budget:
        warnings.append("estimated context exceeds soft budget; expand only with a recorded reason")
    status = "BLOCKED" if missing else "PASS_WITH_WARNING" if warnings else "READY"
    return {
        "schema_version": "1.0",
        "project": "VACINA 01",
        "mode": mode,
        "status": status,
        "selected_files": files,
        "missing": missing,
        "context_estimate": {
            "bytes": total_bytes,
            "tokens_estimate": estimated,
            "soft_budget_tokens": budget,
            "is_billing_measurement": False,
        },
        "warnings": warnings,
        "expansion_policy": policy.get("profiles", {}).get(mode, {}).get("allowed_expansion", []),
        "side_effects": {"publish": False, "schedule": False, "external_contact": False, "spend": False},
        "next_step": "Use this receipt as the compact project cockpit; expand only when a blocker or conflict names the missing source.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the compact VACINA 01 cockpit")
    parser.add_argument("--mode", choices=["STATUS", "START", "PRODUCAO", "AUDITORIA", "REEL"], default="STATUS")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    result = build(args.mode)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if result["status"] != "BLOCKED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
