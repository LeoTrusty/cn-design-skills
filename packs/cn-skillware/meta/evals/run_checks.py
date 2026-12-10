#!/usr/bin/env python3
"""Minimal portable checks for cn-skillware evals.

  python3 packs/cn-skillware/meta/evals/run_checks.py
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.abspath(os.path.join(HERE, "..", ".."))
SKILLS = os.path.join(PACK, "skills")

HOME_PATH_RE = re.compile(
    r"(/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|[A-Za-z]:\\Users\\)"
)

EXPECTED_RUBRIC = {
    "clarify_first",
    "quantified_budgets",
    "tradeoff_articulation",
    "failure_design",
    "pivot_on_constraint",
    "concrete_skillware_contract",
    "composition",
}

REQUIRED_TRIGGER_IDS = {
    "design-pipeline-skillware": ("cn-skillware-design", True),
    "open-skillware": ("cn-skillware-design", True),
    "config-overlay-bmad": ("cn-sw-config-overlay", True),
    "config-overlay-capabilities": ("cn-sw-config-overlay", True),
    "determinism-fake-complete": ("cn-sw-determinism-boundary", True),
    "routing-catalog-near-miss": ("cn-sw-routing-catalog", True),
    "progressive-load-budget": ("cn-sw-progressive-load", True),
    "scaling-when-platform": ("cn-sw-scaling-evolution", True),
    "toy-skill-creator": (None, False),
    "agent-memory": (None, False),
    "ai-dev-iterate": (None, False),
    "frontend-bff": (None, False),
    "delivery-canary": (None, False),
    "design-doc-review": (None, False),
    "skill-distill": (None, False),
}

REQUIRED_SKILLS = [
    "cn-skillware-design",
    "cn-sw-requirements-scoping",
    "cn-sw-runtime-surface",
    "cn-sw-determinism-boundary",
    "cn-sw-orchestration",
    "cn-sw-routing-catalog",
    "cn-sw-artifact-truth",
    "cn-sw-config-overlay",
    "cn-sw-progressive-load",
    "cn-sw-authority-review",
    "cn-sw-verification-stack",
    "cn-sw-packaging-release",
    "cn-sw-host-adapter",
    "cn-sw-scaling-evolution",
    "cn-sw-architecture-diagram",
]

REQUIRED_EVAL_IDS = {
    "toy-skill-md-trap",
    "prompt-only-gate-trap",
    "boss-pipeline-smoke",
}


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    errors = 0

    def check(cond: bool, msg: str) -> None:
        nonlocal errors
        if not cond:
            print(f"FAIL: {msg}", file=sys.stderr)
            errors += 1
        else:
            print(f"OK: {msg}")

    for name in REQUIRED_SKILLS:
        path = os.path.join(SKILLS, name, "SKILL.md")
        check(os.path.isfile(path), f"skill exists {name}")
        if os.path.isfile(path):
            text = open(path, encoding="utf-8").read()
            check(f"name: {name}" in text or f"name: {name}\n" in text or f"name: {name}\r" in text or f"name: {name}" in text[:200], f"frontmatter name {name}")
            check(not HOME_PATH_RE.search(text), f"no home paths in {name}")

    evals_path = os.path.join(HERE, "evals.json")
    trig_path = os.path.join(HERE, "trigger-evals.json")
    evals = json.load(open(evals_path, encoding="utf-8"))
    trig = json.load(open(trig_path, encoding="utf-8"))

    behaviors = set(evals.get("rubric", {}).get("behaviors", []))
    check(behaviors == EXPECTED_RUBRIC, "rubric behaviors match")

    eval_ids = {e["id"] for e in evals.get("evals", [])}
    check(REQUIRED_EVAL_IDS <= eval_ids, f"required eval ids {REQUIRED_EVAL_IDS}")

    by_id = {t["id"]: t for t in trig.get("triggers", [])}
    for tid, (primary, hit) in REQUIRED_TRIGGER_IDS.items():
        t = by_id.get(tid)
        check(t is not None, f"trigger {tid} present")
        if t is None:
            continue
        check(t.get("should_hit") is hit, f"trigger {tid} should_hit={hit}")
        exp = t.get("expected_primary")
        check(exp == primary, f"trigger {tid} expected_primary={primary}")

    for root, _dirs, files in os.walk(PACK):
        if "node_modules" in root or ".git" in root:
            continue
        for fn in files:
            if not fn.endswith((".md", ".json", ".py")):
                continue
            path = os.path.join(root, fn)
            text = open(path, encoding="utf-8").read()
            if HOME_PATH_RE.search(text):
                # allow this script's pattern itself
                if path.endswith("run_checks.py"):
                    continue
                check(False, f"home path leaked in {os.path.relpath(path, PACK)}")

    # smoke design doc
    smoke = os.path.join(PACK, "docs", "design", "boss-pipeline-smoke.md")
    check(os.path.isfile(smoke), "boss-pipeline-smoke design doc exists")

    if errors:
        fail(f"{errors} check(s) failed")
    print("All cn-skillware checks passed.")


if __name__ == "__main__":
    main()
