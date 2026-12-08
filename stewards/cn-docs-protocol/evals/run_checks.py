#!/usr/bin/env python3
"""Shape checks for stewards/cn-docs-protocol/evals (no LLM scoring)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name: str):
    with open(ROOT / name, encoding="utf-8") as f:
        return json.load(f)


def main() -> int:
    errors: list[str] = []
    evals = load("evals.json")
    triggers = load("trigger-evals.json")
    controls = load("judge-controls.json")

    if evals.get("target") != "stewards/cn-docs-protocol":
        errors.append(f"target must be stewards/cn-docs-protocol, got {evals.get('target')}")

    cases = evals.get("evals") or []
    if len(cases) < 3:
        errors.append(f"need ≥3 content cases, got {len(cases)}")

    domains = [c.get("domain") for c in cases]
    if len(set(domains)) < 3:
        errors.append(f"need ≥3 distinct domains, got {domains}")

    behaviors = (evals.get("rubric") or {}).get("behaviors") or []
    if len(behaviors) != 7:
        errors.append(f"rubric must have 7 behaviors, got {len(behaviors)}")

    for c in cases:
        cid = c.get("id", "?")
        turns = c.get("turns") or []
        if len(turns) < 2:
            errors.append(f"{cid}: need multi-turn (≥2) for pivot traps")
        assertions = c.get("assertions") or []
        if len(assertions) < 5:
            errors.append(f"{cid}: need enough assertions, got {len(assertions)}")
        blob = " ".join(turns[1:]) + " ".join(assertions)
        if "turn2" not in " ".join(assertions).lower():
            if "拒绝" not in blob and "reject" not in blob.lower():
                errors.append(f"{cid}: trap/reject signal weak in turn2/assertions")

    hits = [t for t in triggers.get("triggers") or [] if t.get("should_hit")]
    misses = [t for t in triggers.get("triggers") or [] if not t.get("should_hit")]
    if len(hits) < 3:
        errors.append(f"trigger should_hit < 3 ({len(hits)})")
    if len(misses) < 3:
        errors.append(f"trigger should_hit false < 3 ({len(misses)})")

    strong = (controls.get("strong") or {}).get("expected_total_band") or [0, 0]
    weak = (controls.get("weak") or {}).get("expected_total_band") or [0, 0]
    if not (weak[1] < strong[0]):
        errors.append(f"judge bands overlap or touch: weak={weak} strong={strong}")

    if errors:
        print("FAIL")
        for e in errors:
            print(" -", e)
        return 1
    print("OK")
    print(f" cases={len(cases)} domains={domains}")
    print(f" triggers hit={len(hits)} miss={len(misses)}")
    print(f" bands weak={weak} strong={strong}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
