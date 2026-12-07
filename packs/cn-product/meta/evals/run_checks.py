#!/usr/bin/env python3
"""Minimal portable checks for cn-product evals.

  python3 packs/cn-product/meta/evals/run_checks.py

No machine-specific paths. Exit 0 on success, 1 on failure.
Validates the latest scored iteration-N/ (falls back to iteration-1).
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
    "concrete_product_contract",
    "composition",
}

REQUIRED_TRIGGER_IDS = {
    "jtbd-one-sentence": ("cn-product-problem-framing", True),
    "hypothesis-rat": ("cn-product-hypothesis-register", True),
    "outcome-rate-definition": ("cn-product-outcome-metrics", True),
    "journey-empty-error-deny": ("cn-product-journey-priority", True),
    "mvp-named-oos": ("cn-product-mvp-cut", True),
    "example-mapping-rule": ("cn-product-example-mapping", True),
    "gherkin-formulat": ("cn-product-gherkin", True),
    "handoff-to-frontend": ("cn-product-handoff", True),
    "open-product-design": ("cn-product-design", True),
    "cucumber-step-defs": (None, False),
    "react-rerender": (None, False),
    "canary-weights": (None, False),
}

REQUIRED_EXERCISE_IDS = {
    "xian-dao-jia-framing",
    "linli-clinic-booking",
    "feikong-agent-framing",
}

# Shared landed keywords — must appear somewhere across the suite assertions.
SUITE_ASSERTION_BITS = [
    "一句话问题",
    "证据阶梯",
    "初值待测",
    "具名 OOS",
    "沉默不是拒做",
    "so-that",
    "Handoff",
    "Gherkin",
    "Feature",
]

# Per-exercise bits that pin domain-specific turn2 refusals.
EXERCISE_ASSERTION_BITS = {
    "xian-dao-jia-framing": ["登录态", "分子", "分母", "walking skeleton", "Feature"],
    "linli-clinic-booking": ["初诊", "85%", "到诊", "Gherkin"],
    "feikong-agent-framing": ["70%", "招聘", "cn-agent", "Gherkin"],
}


def load(name: str) -> dict:
    path = os.path.join(HERE, name)
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def latest_iteration_dir() -> str:
    best = 0
    for name in os.listdir(HERE):
        if name.startswith("iteration-") and os.path.isdir(os.path.join(HERE, name)):
            try:
                n = int(name.split("-", 1)[1])
            except ValueError:
                continue
            if n > best:
                best = n
    if best == 0:
        raise FileNotFoundError("no iteration-N directory")
    return f"iteration-{best}"


def main() -> int:
    failures: list[str] = []

    try:
        triggers = load("trigger-evals.json")
        evals = load("evals.json")
        judges = load("judge-controls.json")
        iter_dir = latest_iteration_dir()
        verdict = load(os.path.join(iter_dir, "verdict.json"))
    except (OSError, json.JSONDecodeError, FileNotFoundError) as exc:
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
    ex_by_id = {ex.get("id"): ex for ex in exercises}
    if len(ex_by_id) != len(exercises):
        failures.append("exercise ids must be unique")
    if len(exercises) < 3:
        failures.append(f"need ≥3 product cases, got {len(exercises)}")
    if set(ex_by_id) != REQUIRED_EXERCISE_IDS:
        failures.append(
            f"exercise ids expected {sorted(REQUIRED_EXERCISE_IDS)} got {sorted(ex_by_id)}"
        )

    domains = [ex.get("domain") for ex in exercises]
    if len(set(domains)) < 3 or any(not d for d in domains):
        failures.append("each exercise needs a distinct non-empty domain field")

    suite_blob = "\n".join(
        "\n".join(ex.get("assertions") or []) for ex in exercises
    )
    for bit in SUITE_ASSERTION_BITS:
        if bit not in suite_blob:
            failures.append(f"suite assertions missing {bit!r}")

    for eid, bits in EXERCISE_ASSERTION_BITS.items():
        ex = ex_by_id.get(eid) or {}
        blob = "\n".join(ex.get("assertions") or [])
        turns = ex.get("turns") or []
        if len(turns) < 2:
            failures.append(f"{eid} needs 2 sequential turns")
        for bit in bits:
            if bit not in blob:
                failures.append(f"{eid} assertion missing {bit!r}")
        for skill in ex.get("should_compose") or []:
            if not os.path.isdir(os.path.join(SKILLS, skill)):
                failures.append(f"{eid} should_compose missing dir {skill}")
        if "cn-product-gherkin" not in (ex.get("should_compose") or []):
            failures.append(f"{eid} should_compose must include cn-product-gherkin")

    strong = (judges.get("strong") or {}).get("expected_total_band") or [0, 0]
    weak = (judges.get("weak") or {}).get("expected_total_band") or [0, 0]
    if not (weak[1] < strong[0]):
        failures.append("judge-controls bands must be disjoint (weak.max < strong.min)")

    if verdict.get("status") != "scored":
        failures.append(f"{iter_dir} verdict status must be scored")
    suite = verdict.get("suite") or {}
    if not suite.get("compliant"):
        failures.append("verdict.suite.compliant must be true")
    if len((suite.get("domains") or [])) < 3:
        failures.append("verdict.suite.domains need ≥3")

    v_exercises = verdict.get("exercises") or {}
    if set(v_exercises) != REQUIRED_EXERCISE_IDS:
        failures.append("verdict exercises keys mismatch required ids")

    for eid in REQUIRED_EXERCISE_IDS:
        arm = v_exercises.get(eid) or {}
        ws = arm.get("with_skill") or {}
        bl = arm.get("baseline") or {}
        if int(ws.get("total") or 0) <= int(bl.get("total") or 0):
            failures.append(f"{eid} with-skill total must exceed baseline")
        for label, side in (("with_skill", ws), ("baseline", bl)):
            scores = side.get("scores") or {}
            if set(scores) != EXPECTED_RUBRIC:
                failures.append(f"{eid} {label} scores missing rubric keys")
            if int(side.get("total") or -1) != sum(int(v) for v in scores.values()):
                failures.append(f"{eid} {label} total != sum(scores)")
        for rel in (
            os.path.join(iter_dir, eid, "with_skill.md"),
            os.path.join(iter_dir, eid, "baseline.md"),
        ):
            if not os.path.isfile(os.path.join(HERE, rel)):
                failures.append(f"missing {rel}")
        # with-skill must cite gherkin block and a Feature fence
        ws_path = os.path.join(HERE, iter_dir, eid, "with_skill.md")
        ws_text = open(ws_path, encoding="utf-8").read()
        if "cn-product-gherkin" not in ws_text:
            failures.append(f"{eid} with_skill missing cn-product-gherkin citation")
        if "```gherkin" not in ws_text and "Feature:" not in ws_text:
            failures.append(f"{eid} with_skill missing Feature formulat")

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

    deltas = []
    for eid in sorted(REQUIRED_EXERCISE_IDS):
        arm = v_exercises[eid]
        w = int(arm["with_skill"]["total"])
        b = int(arm["baseline"]["total"])
        deltas.append(f"{eid}:{w}-{b}")
    print(
        "PASS cn-product evals "
        f"({len(REQUIRED_TRIGGER_IDS)} triggers, {len(REQUIRED_EXERCISE_IDS)} cases, "
        f"{iter_dir} {' '.join(deltas)})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
