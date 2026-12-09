#!/usr/bin/env python3
"""Resolve docs protocol paths. Exit 1 on scaffold gap / Forbidden; 2 on usage."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from _lib import resolve  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path, default=Path.cwd(), help="target repo root")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument(
        "--allow-defaults",
        action="store_true",
        help="exit 0 even when using shipped defaults (still print gaps)",
    )
    args = ap.parse_args()
    repo = args.repo.resolve()
    if not repo.is_dir():
        print(f"usage error: not a directory: {repo}", file=sys.stderr)
        return 2

    r = resolve(repo)
    table = {
        "repo": str(r.repo),
        "source": r.source,
        "config_path": str(r.config_path) if r.config_path else None,
        "standing_paths": r.data["standing_paths"],
        "protocol_roots": r.data["protocol_roots"],
        "review_root": r.data["review_root"],
        "artifact_root": r.data["artifact_root"],
        "generated_root": r.data["generated_root"],
        "read_map_path": r.data["read_map_path"],
        "term_canon_path": r.data.get("term_canon_path") or "",
        "terminology_path": r.data.get("terminology_path") or "",
        "decision_root": r.data.get("decision_root") or "",
        "index.map": r.data["index"]["map"],
        "index.status": r.data["index"]["status"],
        "budget_profile": r.data["budget_profile"],
        "promote_requires_human": r.data["promote_requires_human"],
        "unmanaged_globs": r.data["unmanaged_globs"],
        "research_globs": list(r.data.get("research_globs") or []),
        "gaps": r.gaps,
    }

    if args.json:
        print(json.dumps(table, ensure_ascii=False, indent=2))
    else:
        print(f"source={r.source}")
        print(f"config={table['config_path'] or '(defaults)'}")
        for k in (
            "standing_paths",
            "protocol_roots",
            "review_root",
            "artifact_root",
            "generated_root",
            "read_map_path",
            "term_canon_path",
            "terminology_path",
            "decision_root",
            "index.map",
            "index.status",
            "budget_profile",
            "promote_requires_human",
            "unmanaged_globs",
            "research_globs",
        ):
            print(f"  {k}: {table[k]}")
        if r.gaps:
            print("gaps:")
            for g in r.gaps:
                print(f"  - {g}")
        else:
            print("gaps: (none)")

    blocking = [g for g in r.gaps if "scaffold gap" in g or "Forbidden" in g]
    if r.source == "defaults" and not args.allow_defaults:
        blocking.append("using defaults without project docs.toml")
    if blocking:
        print("FAIL: resolve/scaffold gap", file=sys.stderr)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
