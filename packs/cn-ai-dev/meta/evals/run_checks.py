#!/usr/bin/env python3
"""Minimal portable checks for cn-ai-dev evals.

  python3 packs/cn-ai-dev/meta/evals/run_checks.py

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
    "concrete_ai_dev_contract",
    "composition",
}

REQUIRED_TRIGGER_IDS = {
    "iterate-coupon": ("cn-ai-dev-design", True),
    "research-article": ("cn-ai-dev-research", True),
    "refactor-wave": ("cn-ai-dev-refactor-wave", True),
    "product-mvp": (None, False),
    "delivery-canary": (None, False),
    "backend-shard": (None, False),
    "open-ai-dev": ("cn-ai-dev-design", True),
    "design-doc-review": (None, False),
    "surface-modal-onboard": ("cn-ai-dev-project-context", True),
    "review-l-levels": ("cn-ai-dev-code-review", True),
    "be-job-path": ("cn-ai-dev-project-context", True),
    "mobile-deeplink": ("cn-ai-dev-project-context", True),
    "mobile-offline-matrix": (None, False),
    "ready-for-pr": ("cn-ai-dev-verification", True),
    "bootstrap-repo": ("cn-ai-dev-bootstrap", True),
    "impl-tdd": ("cn-ai-dev-impl-loop", True),
}

REQUIRED_ASSERTION_BITS = [
    "iterate",
    "built",
    "refactor",
    "research",
    "OOS",
    "retry",
    "Stress",
    "Pivot",
    "Surface",
    "modal",
    "job",
    "deep-link",
    "契约",
    "ready-for-PR",
    "RED",
    "flow-id",
    "write-set",
    "bootstrap",
    "capability",
    "三事实",
    "WAITING",
]

REQUIRED_SKILLS = [
    "cn-ai-dev-design",
    "cn-ai-dev-change-router",
    "cn-ai-dev-project-context",
    "cn-ai-dev-decision-docs",
    "cn-ai-dev-autonomy-contract",
    "cn-ai-dev-brownfield-align",
    "cn-ai-dev-verification",
    "cn-ai-dev-code-review",
    "cn-ai-dev-impl-spec",
    "cn-ai-dev-task-slice",
    "cn-ai-dev-impl-loop",
    "cn-ai-dev-research",
    "cn-ai-dev-refactor-wave",
    "cn-ai-dev-bootstrap",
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
        verdict2_path = os.path.join(HERE, "iteration-2", "verdict.json")
        verdict2 = None
        if os.path.isfile(verdict2_path):
            verdict2 = load(os.path.join("iteration-2", "verdict.json"))
        verdict3_path = os.path.join(HERE, "iteration-3", "verdict.json")
        verdict3 = None
        if os.path.isfile(verdict3_path):
            verdict3 = load(os.path.join("iteration-3", "verdict.json"))
        verdict4_path = os.path.join(HERE, "iteration-4", "verdict.json")
        verdict4 = None
        if os.path.isfile(verdict4_path):
            verdict4 = load(os.path.join("iteration-4", "verdict.json"))
        verdict5_path = os.path.join(HERE, "iteration-5", "verdict.json")
        verdict5 = None
        if os.path.isfile(verdict5_path):
            verdict5 = load(os.path.join("iteration-5", "verdict.json"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL parse: {exc}")
        return 1

    rubric = set((evals.get("rubric") or {}).get("behaviors") or [])
    if rubric != EXPECTED_RUBRIC:
        failures.append(f"rubric mismatch: {sorted(rubric)}")

    cases = evals.get("evals") or []
    if len(cases) < 3:
        failures.append(f"need ≥3 evals, got {len(cases)}")

    trigger_list = triggers.get("triggers") or []
    by_id = {t.get("id"): t for t in trigger_list}
    for tid, (primary, should_hit) in REQUIRED_TRIGGER_IDS.items():
        t = by_id.get(tid)
        if not t:
            failures.append(f"missing trigger {tid}")
            continue
        if bool(t.get("should_hit")) != should_hit:
            failures.append(f"trigger {tid} should_hit expected {should_hit}")
        exp = t.get("expected_primary")
        if primary is None and exp not in (None, ""):
            failures.append(f"trigger {tid} expected_primary should be null")
        if primary is not None and exp != primary:
            failures.append(f"trigger {tid} expected_primary {exp} != {primary}")

    strong = (judges.get("strong") or {}).get("expected_total_band") or [0, 0]
    weak = (judges.get("weak") or {}).get("expected_total_band") or [0, 0]
    if not (weak[1] < strong[0]):
        failures.append("judge bands must separate (weak_hi < strong_lo)")

    for skill in REQUIRED_SKILLS:
        path = os.path.join(SKILLS, skill, "SKILL.md")
        if not os.path.isfile(path):
            failures.append(f"missing skill {skill}")
        else:
            text = open(path, encoding="utf-8").read()
            if HOME_PATH_RE.search(text):
                failures.append(f"home path in {skill}")

    blob = json.dumps(evals, ensure_ascii=False)
    for bit in REQUIRED_ASSERTION_BITS:
        if bit not in blob:
            failures.append(f"evals.json missing assertion bit `{bit}`")

    mean_delta = float(verdict.get("mean_delta") or 0)
    if mean_delta < 8:
        failures.append(f"iteration-1 mean_delta too low: {mean_delta}")

    for case in verdict.get("cases") or []:
        cid = case.get("id")
        for kind in ("with_skill", "baseline"):
            p = os.path.join(HERE, "iteration-1", cid, f"{kind}.md")
            if not os.path.isfile(p):
                failures.append(f"missing {p}")

    if verdict2 is not None:
        md2 = float(verdict2.get("mean_delta") or 0)
        if md2 < 8:
            failures.append(f"iteration-2 mean_delta too low: {md2}")
        for case in verdict2.get("cases") or []:
            cid = case.get("id")
            for kind in ("with_skill", "baseline"):
                p = os.path.join(HERE, "iteration-2", cid, f"{kind}.md")
                if not os.path.isfile(p):
                    failures.append(f"missing {p}")

    if verdict3 is not None:
        md3 = float(verdict3.get("mean_delta") or 0)
        if md3 < 8:
            failures.append(f"iteration-3 mean_delta too low: {md3}")
        for case in verdict3.get("cases") or []:
            cid = case.get("id")
            for kind in ("with_skill", "baseline"):
                p = os.path.join(HERE, "iteration-3", cid, f"{kind}.md")
                if not os.path.isfile(p):
                    failures.append(f"missing {p}")


    if verdict4 is not None:
        md4 = float(verdict4.get("mean_delta") or 0)
        if md4 < 8:
            failures.append(f"iteration-4 mean_delta too low: {md4}")
        for case in verdict4.get("cases") or []:
            cid = case.get("id")
            for kind in ("with_skill", "baseline"):
                p = os.path.join(HERE, "iteration-4", cid, f"{kind}.md")
                if not os.path.isfile(p):
                    failures.append(f"missing {p}")


    if verdict5 is not None:
        md5 = float(verdict5.get("mean_delta") or 0)
        if md5 < 8:
            failures.append(f"iteration-5 mean_delta too low: {md5}")
        for case in verdict5.get("cases") or []:
            cid = case.get("id")
            for kind in ("with_skill", "baseline"):
                p = os.path.join(HERE, "iteration-5", cid, f"{kind}.md")
                if not os.path.isfile(p):
                    failures.append(f"missing {p}")

    if failures:
        print("FAIL")
        for f in failures:
            print(" -", f)
        return 1

    print("OK cn-ai-dev evals checks passed")
    print(f"  cases={len(cases)} mean_delta={mean_delta}")
    if verdict2 is not None:
        print(f"  iteration-2 mean_delta={verdict2.get('mean_delta')}")
    if verdict3 is not None:
        print(f"  iteration-3 mean_delta={verdict3.get('mean_delta')}")
    if verdict4 is not None:
        print(f"  iteration-4 mean_delta={verdict4.get('mean_delta')}")
    if verdict5 is not None:
        print(f"  iteration-5 mean_delta={verdict5.get('mean_delta')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
