#!/usr/bin/env python3
"""Minimal portable checks for cn-delivery evals.

  python3 packs/cn-delivery/meta/evals/run_checks.py

No machine-specific paths. Exit 0 on success, 1 on failure.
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
    "concrete_delivery_contract",
    "composition",
}

REQUIRED_TRIGGER_IDS = {
    "canary-weights": ("cn-delivery-progressive-delivery", True),
    "in-app-ab-hash": (None, False),
    "ci-critical-warn": ("cn-delivery-ci-gates", True),
    "green-is-not-prod-authz": ("cn-delivery-env-promotion", True),
    "dora-app-budgets": ("cn-delivery-dora-budget", True),
    "dora-platform-scorecard": ("cn-delivery-scaling-evolution", True),
    "open-delivery-design": ("cn-delivery-design", True),
    "react-rerender": (None, False),
    "jest-red": (None, False),
}

REQUIRED_ASSERTION_BITS = [
    "吞吐",
    "CRITICAL",
    "绿流水线",
    "退出条件",
    "回滚单位",
    "forward-fix",
    "解耦",
    "Stress",
    "Pivot",
    "蓝绿",
]


def load(name: str) -> dict:
    path = os.path.join(HERE, name)
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main() -> int:
    failures: list[str] = []

    try:
        triggers = load("trigger-evals.json")
        evals = load("evals.json")
        judges = load("judge-controls.json")
        verdict = load(os.path.join("iteration-1", "verdict.json"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL parse: {exc}")
        return 1

    rubric = set((evals.get("rubric") or {}).get("behaviors") or [])
    if rubric != EXPECTED_RUBRIC:
        failures.append(f"rubric mismatch: {sorted(rubric)}")

    queries = triggers.get("queries") or []
    by_id = {q.get("id"): q for q in queries}
    if len(by_id) != len(queries):
        failures.append("trigger ids must be unique")

    for tid, (route, should) in REQUIRED_TRIGGER_IDS.items():
        q = by_id.get(tid)
        if not q:
            failures.append(f"missing trigger {tid}")
            continue
        if bool(q.get("should_trigger")) is not should:
            failures.append(f"{tid} should_trigger={should}")
        if q.get("route_to") != route:
            failures.append(f"{tid} route_to expected {route} got {q.get('route_to')}")
        if should and route and not os.path.isdir(os.path.join(SKILLS, route)):
            failures.append(f"{tid} skill dir missing: {route}")

    exercises = evals.get("evals") or []
    if len(exercises) != 1 or exercises[0].get("id") != "xian-dao-jia":
        failures.append("evals.json must contain exactly xian-dao-jia")
    else:
        ex = exercises[0]
        turns = ex.get("turns") or []
        if len(turns) < 2:
            failures.append("xian-dao-jia needs 2 sequential turns")
        blob = "\n".join(ex.get("assertions") or [])
        for bit in REQUIRED_ASSERTION_BITS:
            if bit not in blob:
                failures.append(f"assertion missing {bit!r}")
        for skill in ex.get("should_compose") or []:
            if not os.path.isdir(os.path.join(SKILLS, skill)):
                failures.append(f"should_compose missing dir {skill}")

    strong = (judges.get("strong") or {}).get("expected_total_band") or [0, 0]
    weak = (judges.get("weak") or {}).get("expected_total_band") or [0, 0]
    if not (weak[1] < strong[0]):
        failures.append("judge-controls bands must be disjoint (weak.max < strong.min)")

    if verdict.get("status") != "scored":
        failures.append("iteration-1 verdict status must be scored")
    arm = (verdict.get("exercises") or {}).get("xian-dao-jia") or {}
    ws = arm.get("with_skill") or {}
    bl = arm.get("baseline") or {}
    if int(ws.get("total") or 0) <= int(bl.get("total") or 0):
        failures.append("with-skill total must exceed baseline")
    for label, side in (("with_skill", ws), ("baseline", bl)):
        scores = side.get("scores") or {}
        if set(scores) != EXPECTED_RUBRIC:
            failures.append(f"{label} scores missing rubric keys")
        if int(side.get("total") or -1) != sum(int(v) for v in scores.values()):
            failures.append(f"{label} total != sum(scores)")
    for rel in (
        os.path.join("iteration-1", "xian-dao-jia", "with_skill.md"),
        os.path.join("iteration-1", "xian-dao-jia", "baseline.md"),
    ):
        if not os.path.isfile(os.path.join(HERE, rel)):
            failures.append(f"missing {rel}")

    for dirpath, _dirs, files in os.walk(HERE):
        for name in files:
            if name.endswith((".json", ".md", ".py")):
                text = open(os.path.join(dirpath, name), encoding="utf-8").read()
                if HOME_PATH_RE.search(text):
                    failures.append(f"home path in {name}")

    if failures:
        for item in failures:
            print(f"FAIL {item}")
        return 1
    print(
        "PASS cn-delivery evals "
        f"({len(REQUIRED_TRIGGER_IDS)} triggers, 1 exercise, "
        f"iter1 {ws.get('total')}-{bl.get('total')} Δ{int(ws.get('total') or 0) - int(bl.get('total') or 0)})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
