#!/usr/bin/env python3
"""Tier1: scaffold P0 existence. Red → cannot claim scaffold done. Exit 1 fail, 2 usage."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from _lib import resolve  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path, default=Path.cwd())
    args = ap.parse_args()
    repo = args.repo.resolve()
    if not repo.is_dir():
        print(f"usage error: not a directory: {repo}", file=sys.stderr)
        return 2

    r = resolve(repo)
    errors: list[str] = []

    if r.config_path is None or not r.config_path.is_file():
        errors.append("missing .steward/docs.toml")
    errors.extend(r.gaps)

    required_files = [
        ("standing", [repo / p for p in r.data["standing_paths"]]),
        ("index.map", [r.path("map")]),
        ("index.status", [r.path("status")]),
        ("read_map", [repo / r.data["read_map_path"]]),
    ]
    for label, paths in required_files:
        for p in paths:
            if not p.is_file():
                errors.append(f"missing {label}: {p.relative_to(repo)}")

    for root_key in ("protocol_roots",):
        for rel in r.data[root_key]:
            d = repo / rel
            if not d.exists():
                errors.append(f"missing protocol_roots dir: {rel}")

    for rel_key in ("review_root", "artifact_root", "generated_root"):
        d = repo / r.data[rel_key]
        if not d.exists():
            errors.append(f"missing {rel_key} dir: {r.data[rel_key]}")

    # Directory ≠ promote: warn if protocol root has md but no human marker (info only)
    warnings: list[str] = []
    for rel in r.data["protocol_roots"]:
        root = repo / rel
        if not root.is_dir():
            continue
        mds = [p for p in root.rglob("*.md") if p.name != "READ-MAP.md"]
        if mds:
            warnings.append(
                f"{rel} has {len(mds)} md file(s) besides READ-MAP "
                f"(path ≠ promote; confirm ledger before treating as protocol)"
            )

    if errors:
        print("FAIL: scaffold P0")
        for e in errors:
            print(" -", e)
        for w in warnings:
            print(" !", w)
        return 1

    print("OK: scaffold P0")
    print(f" config={r.config_path}")
    print(f" map={r.path('map').relative_to(repo)}")
    print(f" status={r.path('status').relative_to(repo)}")
    print(f" read_map={Path(r.data['read_map_path'])}")
    for w in warnings:
        print(" !", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
