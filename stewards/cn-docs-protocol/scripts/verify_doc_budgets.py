#!/usr/bin/env python3
"""Tier1: standing/protocol line budgets. Red → cannot claim optimize done. Exit 1/2."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from _lib import BUDGET_DEFAULT, line_count, resolve  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path, default=Path.cwd())
    ap.add_argument(
        "--protocol-glob",
        default="**/*.md",
        help="glob under each protocol_root (default **/*.md)",
    )
    args = ap.parse_args()
    repo = args.repo.resolve()
    if not repo.is_dir():
        print(f"usage error: not a directory: {repo}", file=sys.stderr)
        return 2

    r = resolve(repo)
    caps = BUDGET_DEFAULT
    errors: list[str] = []
    report: list[str] = []

    for rel in r.data["standing_paths"]:
        p = repo / rel
        n = line_count(p)
        report.append(f"standing {rel}: {n}/{caps['standing_max_lines']}")
        if not p.is_file():
            errors.append(f"standing missing: {rel}")
        elif n > caps["standing_max_lines"]:
            errors.append(
                f"standing over budget: {rel} {n}>{caps['standing_max_lines']} "
                f"(relocate→condense→explicit raise)"
            )

    for root_rel in r.data["protocol_roots"]:
        root = repo / root_rel
        if not root.is_dir():
            report.append(f"protocol root missing (skip pages): {root_rel}")
            continue
        for p in sorted(root.glob(args.protocol_glob)):
            if not p.is_file() or p.suffix.lower() != ".md":
                continue
            # READ-MAP skeleton may stay short; still count
            n = line_count(p)
            rel = p.relative_to(repo)
            report.append(f"protocol {rel}: {n}/{caps['protocol_page_max_lines']}")
            if n > caps["protocol_page_max_lines"]:
                errors.append(
                    f"protocol over budget: {rel} {n}>{caps['protocol_page_max_lines']}"
                )

    for line in report:
        print(line)

    if errors:
        print("FAIL: budgets")
        for e in errors:
            print(" -", e)
        print("optimize done = FORBIDDEN while red")
        return 1

    print("OK: budgets")
    return 0


if __name__ == "__main__":
    sys.exit(main())
