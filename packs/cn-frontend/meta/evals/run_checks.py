#!/usr/bin/env python3
"""Portable CI checks for the cn-frontend pack evals + skill scaffold.

Resolve paths from __file__ only — no machine-specific homes.

  python3 packs/cn-frontend/meta/evals/run_checks.py

Checks:
  1. evals.json shape + 7-behavior frontend rubric
  2. trigger-evals.json coverage (ownership near-misses)
  3. judge-controls.json strong/weak disjoint bands
  4. Self-containment — no absolute home paths in committed pack text
  5. Skill dirs: frontmatter name == dirname, cn- prefix; components have providers/generic.md
  6. No scaffold leftovers in SKILL.md bodies
  7. Orchestrator routes only pack-local cn-* names
  8. iteration-1 verdict present with both arms (regression signal)
  9. plugin.json name/version consistency across pack manifests

Exit 0 on success, 1 on failure.
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.abspath(os.path.join(HERE, "..", ".."))  # packs/cn-frontend
SKILLS = os.path.join(PACK, "skills")

GREEN, RED, DIM, RESET = "\033[32m", "\033[31m", "\033[2m", "\033[0m"


def ok(msg: str) -> None:
    print(f"{GREEN}PASS{RESET} {msg}")


def fail(msg: str) -> None:
    print(f"{RED}FAIL{RESET} {msg}")


failures: list[str] = []

EXPECTED_RUBRIC = {
    "clarify_first",
    "quantified_budgets",
    "tradeoff_articulation",
    "failure_degraded_ux",
    "pivot_on_constraint",
    "concrete_ui_contract",
    "composition",
}

COMPONENT_SKILLS = {
    "cn-fe-client-state",
    "cn-fe-server-state",
    "cn-fe-data-fetching",
    "cn-fe-rendering-perf",
    "cn-fe-error-ux",
    "cn-fe-routing",
    "cn-fe-view-composition",
    "cn-fe-observability",
    "cn-fe-web-security",
    "cn-fe-a11y",
    "cn-fe-feature-flags",
}

OWNERSHIP_OWNERS = {
    "cn-frontend-design",
    "cn-fe-requirements-scoping",
    "cn-fe-ux-budget",
    "cn-fe-routing",
    "cn-fe-view-composition",
    "cn-fe-client-state",
    "cn-fe-server-state",
    "cn-fe-data-fetching",
    "cn-fe-rendering-perf",
    "cn-fe-error-ux",
    "cn-fe-scaling-evolution",
    "cn-fe-observability",
    "cn-fe-web-security",
    "cn-fe-a11y",
    "cn-fe-feature-flags",
    "cn-fe-architecture-diagram",
}

# Absolute home dirs only — do NOT match API paths like `/users/{id}` (IGNORECASE).
HOME_PATH_RE = re.compile(
    r"("
    r"/Users/[A-Za-z0-9._-]+/"
    r"|/home/[A-Za-z0-9._-]+/"
    r"|[A-Za-z]:\\\\Users\\[A-Za-z0-9._-]+\\"
    r"|[A-Za-z]:/Users/[A-Za-z0-9._-]+/"
    r")"
)
FRONTMATTER_NAME_RE = re.compile(r"^name:\s*([^\s]+)\s*$", re.MULTILINE)
SCAFFOLD_RE = re.compile(
    r"_\(scaffold\)_|Replace scaffold|_Fill quotas|fill during authorship|\| TBD \|",
)


def check_evals_json() -> None:
    path = os.path.join(HERE, "evals.json")
    try:
        ev = json.load(open(path, encoding="utf-8"))
        rubric = set(ev["rubric"]["behaviors"])
        assert rubric == EXPECTED_RUBRIC, f"rubric mismatch: {rubric}"
        assert len(ev["evals"]) >= 1
        for e in ev["evals"]:
            assert e.get("id") and e.get("turns"), f"bad exercise {e}"
            assert e.get("should_compose"), f"{e.get('id')} missing should_compose"
            assert len(e["turns"]) >= 2, f"{e.get('id')} should be multi-turn"
        ok(f"evals.json — {len(ev['evals'])} exercises, 7-behavior rubric intact")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"evals.json: {exc}")
        fail(f"evals.json ({exc})")


def check_trigger_evals() -> None:
    path = os.path.join(HERE, "trigger-evals.json")
    try:
        tg = json.load(open(path, encoding="utf-8"))
        cases = tg.get("cases") or tg.get("queries")
        assert cases and len(cases) >= 10, "too few trigger cases"
        routes = {c.get("route_to") for c in cases if c.get("should_trigger")}
        # Core near-miss owners must appear
        for owner in (
            "cn-frontend-design",
            "cn-fe-client-state",
            "cn-fe-server-state",
            "cn-fe-data-fetching",
            "cn-fe-rendering-perf",
            "cn-fe-ux-budget",
        ):
            assert owner in routes, f"no positive trigger routes to {owner}"
        neg = [c for c in cases if not c.get("should_trigger")]
        assert len(neg) >= 2, "need negative trigger cases"
        ok(f"trigger-evals.json — {len(cases)} cases ({len(routes)} positive routes)")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"trigger-evals.json: {exc}")
        fail(f"trigger-evals.json ({exc})")


def check_judge_controls() -> None:
    path = os.path.join(HERE, "judge-controls.json")
    try:
        jc = json.load(open(path, encoding="utf-8"))
        polarities = {c["polarity"] for c in jc["controls"]}
        assert {"strong", "weak"} <= polarities
        hi_weak = max(
            c["expected_total_max"] for c in jc["controls"] if c["polarity"] == "weak"
        )
        lo_strong = min(
            c["expected_total_min"] for c in jc["controls"] if c["polarity"] == "strong"
        )
        assert hi_weak < lo_strong, f"bands overlap weak≤{hi_weak} strong≥{lo_strong}"
        ok(
            f"judge-controls.json — weak≤{hi_weak} / strong≥{lo_strong} bands disjoint"
        )
    except Exception as exc:  # noqa: BLE001
        failures.append(f"judge-controls.json: {exc}")
        fail(f"judge-controls.json ({exc})")


def check_self_containment() -> None:
    bad: list[str] = []
    skip_dirs = {".git", "node_modules", "iteration-1"}  # iteration may cite agent ids only
    for root, dirs, files in os.walk(PACK):
        dirs[:] = [d for d in dirs if d not in skip_dirs and not d.startswith(".")]
        for name in files:
            if not name.endswith((".md", ".json", ".py", ".txt")):
                continue
            # allow run_checks itself and binary-ish skips
            path = os.path.join(root, name)
            rel = os.path.relpath(path, PACK)
            try:
                text = open(path, encoding="utf-8").read()
            except OSError:
                continue
            if HOME_PATH_RE.search(text):
                # Allow documenting the pattern inside this checker only
                if rel.replace("\\", "/").endswith("meta/evals/run_checks.py"):
                    continue
                bad.append(rel)
    if bad:
        failures.append(f"home paths in: {bad[:5]}")
        fail(f"self-containment — absolute home paths in {bad[:5]}")
    else:
        ok("self-containment — no absolute home paths in pack text")


def check_skills() -> None:
    if not os.path.isdir(SKILLS):
        failures.append("skills/ missing")
        fail("skills/ directory missing")
        return
    names = []
    for entry in sorted(os.listdir(SKILLS)):
        skill_dir = os.path.join(SKILLS, entry)
        if not os.path.isdir(skill_dir):
            continue
        skill_md = os.path.join(skill_dir, "SKILL.md")
        if not os.path.isfile(skill_md):
            failures.append(f"{entry}: no SKILL.md")
            fail(f"{entry} missing SKILL.md")
            continue
        text = open(skill_md, encoding="utf-8").read()
        m = FRONTMATTER_NAME_RE.search(text)
        if not m:
            failures.append(f"{entry}: no frontmatter name")
            fail(f"{entry} missing frontmatter name")
            continue
        name = m.group(1)
        names.append(name)
        if name != entry:
            failures.append(f"{entry}: name {name} != dir")
            fail(f"{entry}: frontmatter name `{name}` != directory")
        if not name.startswith("cn-"):
            failures.append(f"{name}: missing cn- prefix")
            fail(f"{name} must start with cn-")
        if SCAFFOLD_RE.search(text):
            failures.append(f"{entry}: scaffold leftovers")
            fail(f"{entry} still has scaffold/TBD leftovers")
        if entry in COMPONENT_SKILLS:
            generic = os.path.join(skill_dir, "references", "providers", "generic.md")
            if not os.path.isfile(generic):
                failures.append(f"{entry}: missing generic.md")
                fail(f"{entry} component missing providers/generic.md")
    missing_owners = OWNERSHIP_OWNERS - set(names)
    if missing_owners:
        failures.append(f"missing skills on disk: {missing_owners}")
        fail(f"ownership skills missing on disk: {sorted(missing_owners)}")
    else:
        ok(f"skills — {len(names)} dirs, names/prefix/generic/scaffold checks ok")


def check_orchestrator_routes() -> None:
    path = os.path.join(SKILLS, "cn-frontend-design", "SKILL.md")
    try:
        text = open(path, encoding="utf-8").read()
        # Extract backtick cn-* references that look like skill routes
        cited = set(re.findall(r"`(cn-[a-z0-9-]+)`", text))
        # Must not cite mobile/agent deep skills as primary routes
        foreign = {c for c in cited if c.startswith("cn-mobile-") or c.startswith("cn-agent-")}
        assert not foreign, f"orchestrator cites foreign pack skills: {foreign}"
        for required in ("cn-fe-client-state", "cn-fe-server-state", "cn-fe-ux-budget"):
            assert required in cited, f"orchestrator missing {required}"
        ok(f"orchestrator routes — {len(cited)} cn-* citations, pack-local")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"orchestrator: {exc}")
        fail(f"orchestrator routes ({exc})")


def check_iteration_1() -> None:
    verdict_p = os.path.join(HERE, "iteration-1", "verdict.json")
    try:
        v = json.load(open(verdict_p, encoding="utf-8"))
        arms = v["arms"]
        assert "with_skill" in arms and "baseline" in arms
        ws = arms["with_skill"]["total"]
        bl = arms["baseline"]["total"]
        assert isinstance(ws, int) and isinstance(bl, int)
        assert ws > bl, "with-skill should beat baseline in iteration-1"
        assert arms["with_skill"].get("block_invocation_real") is True
        ok(f"iteration-1 verdict — with-skill {ws}/35 vs baseline {bl}/35")
    except FileNotFoundError:
        failures.append("iteration-1/verdict.json missing")
        fail("iteration-1 verdict missing — run a with-skill vs baseline pass")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"iteration-1: {exc}")
        fail(f"iteration-1 ({exc})")


def check_iteration_2() -> None:
    """Variance pass: hardened trap + admin-dashboard + microfrontend-trap."""
    verdict_p = os.path.join(HERE, "iteration-2", "verdict.json")
    try:
        v = json.load(open(verdict_p, encoding="utf-8"))
        ex = v["exercises"]
        required = {
            "client-vs-server-trap",
            "admin-dashboard",
            "microfrontend-trap",
        }
        assert required <= set(ex), f"missing exercises {required - set(ex)}"
        for name, row in ex.items():
            ws = row["with_skill"]["total"]
            bl = row["baseline"]["total"]
            assert ws > bl, f"{name}: with-skill {ws} should beat baseline {bl}"
            assert row["with_skill"].get("block_invocation_real") is True
        mean_d = v["summary_totals"]["mean_delta"]
        ok(
            f"iteration-2 verdict — 3 exercises, mean Δ +{mean_d} "
            f"(trap/admin/mfe all with>baseline)"
        )
    except FileNotFoundError:
        failures.append("iteration-2/verdict.json missing")
        fail("iteration-2 verdict missing — run variance with-skill vs baseline")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"iteration-2: {exc}")
        fail(f"iteration-2 ({exc})")



def check_iteration_3() -> None:
    """Variance: dual-track-audit-trap + edge-rewrite-seo-trap + zones-proxy-hydrate-trap."""
    verdict_p = os.path.join(HERE, "iteration-3", "verdict.json")
    try:
        v = json.load(open(verdict_p, encoding="utf-8"))
        ex = v["exercises"]
        required = {
            "dual-track-audit-trap",
            "edge-rewrite-seo-trap",
            "zones-proxy-hydrate-trap",
        }
        assert required <= set(ex), f"missing exercises {required - set(ex)}"
        for name, row in ex.items():
            ws = row["with_skill"]["total"]
            bl = row["baseline"]["total"]
            assert ws > bl, f"{name}: with-skill {ws} should beat baseline {bl}"
            assert row["with_skill"].get("block_invocation_real") is True
        mean_d = v["summary_totals"]["mean_delta"]
        ok(
            f"iteration-3 verdict — 3 exercises, mean Δ +{mean_d} "
            f"(dual-track/edge-seo/zones-hydrate all with>baseline)"
        )
    except FileNotFoundError:
        failures.append("iteration-3/verdict.json missing")
        fail("iteration-3 verdict missing — run variance with-skill vs baseline")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"iteration-3: {exc}")
        fail(f"iteration-3 ({exc})")

def check_manifests() -> None:
    paths = [
        os.path.join(PACK, "plugin.json"),
        os.path.join(PACK, ".claude-plugin", "plugin.json"),
        os.path.join(PACK, ".codex-plugin", "plugin.json"),
    ]
    try:
        versions = []
        names = []
        for p in paths:
            if not os.path.isfile(p):
                failures.append(f"missing {p}")
                fail(f"manifest missing: {os.path.relpath(p, PACK)}")
                return
            data = json.load(open(p, encoding="utf-8"))
            names.append(data.get("name"))
            versions.append(data.get("version"))
        assert len(set(versions)) == 1, f"version drift {versions}"
        assert all(n and str(n).startswith("cn-") for n in names), names
        ok(f"manifests — name/version aligned ({versions[0]})")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"manifests: {exc}")
        fail(f"manifests ({exc})")


def main() -> int:
    print(f"{DIM}cn-frontend run_checks — pack root {PACK}{RESET}")
    check_evals_json()
    check_trigger_evals()
    check_judge_controls()
    check_self_containment()
    check_skills()
    check_orchestrator_routes()
    check_iteration_1()
    check_iteration_2()
    check_iteration_3()
    check_manifests()
    print()
    if failures:
        print(f"{RED}{len(failures)} failure(s){RESET}")
        for f in failures:
            print(f"  - {f}")
        return 1
    print(f"{GREEN}All checks passed{RESET}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
