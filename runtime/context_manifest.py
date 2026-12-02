#!/usr/bin/env python3
"""Build a small, hash-based context receipt for a named project mode."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ROOT / "config" / "context_profiles.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build(mode: str = "STATUS") -> dict[str, Any]:
    profiles = json.loads(PROFILES.read_text(encoding="utf-8"))
    selected = profiles["profiles"][mode]
    files: list[dict[str, Any]] = []
    missing: list[str] = []
    for relative in selected:
        path = ROOT / relative
        if not path.is_file():
            missing.append(relative)
            continue
        files.append(
            {
                "path": relative,
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
            }
        )
    return {
        "schema_version": "1.0",
        "mode": mode,
        "status": "READY" if not missing else "BLOCKED",
        "files": files,
        "missing": missing,
        "token_policy": "hashes_and_selected_files_only",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["STATUS", "START", "PRODUCAO", "AUDITORIA", "REEL"], default="STATUS")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    receipt = build(args.mode)
    rendered = json.dumps(receipt, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if receipt["status"] == "READY" else 1


if __name__ == "__main__":
    raise SystemExit(main())
