#!/usr/bin/env python3
"""Ensure project explore overlay exists. Exit 0 always unless usage/IO error.

Creates `.steward/explore.toml`, local list stubs, and `network-seeds.md`
(from shipped default) when missing. Never overwrites. Prefer
resolve_explore_config.py (ensure on by default); this script is for explicit
first-run only.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from _lib import ensure_project_config  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path, default=Path.cwd(), help="target repo root")
    args = ap.parse_args()
    repo = args.repo.resolve()
    if not repo.is_dir():
        print(f"usage error: not a directory: {repo}", file=sys.stderr)
        return 2

    created = ensure_project_config(repo)
    if created:
        print("created:")
        for p in created:
            print(f"  - {p}")
    else:
        print("ok: project explore overlay already present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
