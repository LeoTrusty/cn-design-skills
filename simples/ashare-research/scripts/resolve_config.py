#!/usr/bin/env python3
"""Resolve install-state + overlay into a JSON document for skills/checkers."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.paths import custom_root, env_repo_root, install_state_root, package_root
from lib.policy import load_source_policy


def main() -> int:
    ap = argparse.ArgumentParser(description="Resolve ashare-research config layers")
    ap.add_argument("--root", type=Path, default=None, help="project repo root")
    ap.add_argument("--json", action="store_true", help="print JSON (default)")
    args = ap.parse_args()
    repo = (args.root or env_repo_root()).resolve()
    ist = install_state_root(repo)
    custom = custom_root(repo)
    sources = custom / "sources.toml"
    policy_toml = custom / "policy.toml"
    try:
        pol = load_source_policy(sources, policy_toml if policy_toml.is_file() else None)
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    out = {
        "repo_root": str(repo),
        "package_root": str(package_root()),
        "install_state": str(ist),
        "custom": str(custom),
        "artifacts_root": str(repo / ".research"),
        "sources_policy": str(sources),
        "policy": {
            "blacklist": pol.blacklist,
            "priority": {"high": pol.high, "mid": pol.mid, "low": pol.low},
            "matching": {"suffix_rules": pol.suffix_rules},
            "gates": {
                "deny_blacklist": pol.deny_blacklist,
                "require_high_for_complete": pol.require_high_for_complete,
            },
        },
        "templates": {
            "custom": str(custom / "templates"),
            "shipped": str(package_root() / "templates"),
            "priority": ["custom", "shipped"],
        },
        "rubric": str(custom / "rubrics" / "review.md"),
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
