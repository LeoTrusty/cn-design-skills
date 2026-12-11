#!/usr/bin/env python3
"""Resolve cn-tech-explore config. Exit 1 on config errors; 2 on usage.

By default ensures `.steward/explore.toml` exists (copy from shipped example if
missing; never overwrite). Pass --no-ensure for read-only resolve.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from _lib import resolve  # noqa: E402

PRINT_KEYS = (
    "local_articles_md",
    "local_repos_md",
    "local_repos_resolved",
    "network_seeds_md",
    "network_seeds_source",
    "network_seeds_resolved",
    "output_root",
    "output_root_resolved",
    "skip_channels",
    "max_candidates",
    "network_fetch_mode",
    "webbridge_skill",
    "network_fetch_talk_source",
    "network_fetch_talk_resolved",
    "network_policy_facts",
    "network_before_empty",
)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path, default=Path.cwd(), help="target repo root")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument(
        "--no-ensure",
        action="store_true",
        help="do not create missing .steward/explore.toml / list stubs",
    )
    args = ap.parse_args()
    repo = args.repo.resolve()
    if not repo.is_dir():
        print(f"usage error: not a directory: {repo}", file=sys.stderr)
        return 2

    r = resolve(repo, ensure=not args.no_ensure)
    table = {
        "repo": str(r.repo),
        "source": r.source,
        "config_path": str(r.config_path) if r.config_path else None,
        "created": r.created,
        "local_articles_md": r.data["local_articles_md"],
        "local_repos_md": r.data["local_repos_md"],
        "local_repos_resolved": r.data.get("_local_repos_resolved", []),
        "network_seeds_md": r.data["network_seeds_md"],
        "network_seeds_source": r.network_seeds_source,
        "network_seeds_resolved": r.data.get("_network_seeds_resolved", ""),
        "output_root": r.data["output_root"],
        "output_root_resolved": r.data.get("_output_root_resolved", ""),
        "skip_channels": r.data["skip_channels"],
        "max_candidates": r.data["max_candidates"],
        "network_fetch_mode": r.data["network_fetch_mode"],
        "webbridge_skill": r.data["webbridge_skill"],
        "network_fetch_talk_source": r.network_fetch_talk_source,
        "network_fetch_talk_resolved": r.data.get("_network_fetch_talk_resolved", ""),
        "network_policy_facts": r.data["network_policy_facts"],
        "network_before_empty": not bool(r.data.get("_network_before_text")),
        "gaps": r.gaps,
        "errors": r.errors,
    }

    if args.json:
        print(json.dumps(table, ensure_ascii=False, indent=2))
    else:
        print(f"source={r.source}")
        print(f"config={table['config_path'] or '(defaults)'}")
        if r.created:
            print("created:")
            for p in r.created:
                print(f"  - {p}")
        for k in PRINT_KEYS:
            print(f"  {k}: {table[k]}")
        if r.gaps:
            print("gaps:")
            for g in r.gaps:
                print(f"  - {g}")
        if r.errors:
            print("errors:")
            for e in r.errors:
                print(f"  - {e}")

    return 1 if r.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
