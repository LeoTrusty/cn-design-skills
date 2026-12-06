#!/usr/bin/env python3
"""Portable CI checks for the cn-mobile pack evals + skill scaffold.

  python3 packs/cn-mobile/meta/evals/run_checks.py

Exit 0 on success, 1 on failure.
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.abspath(os.path.join(HERE, "..", ".."))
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
    "cn-mobile-client-state",
    "cn-mobile-remote-state",
    "cn-mobile-networking",
    "cn-mobile-hybrid-webview",
    "cn-mobile-offline-sync",
    "cn-mobile-runtime-perf",
    "cn-mobile-error-ux",
    "cn-mobile-navigation",
    "cn-mobile-screen-composition",
    "cn-mobile-app-lifecycle",
    "cn-mobile-observability",
    "cn-mobile-security",
    "cn-mobile-a11y",
    "cn-mobile-feature-flags",
    "cn-mobile-ux-budget",
}

OWNERSHIP_OWNERS = {
    "cn-mobile-design",
    "cn-mobile-requirements-scoping",
    "cn-mobile-ux-budget",
    "cn-mobile-navigation",
    "cn-mobile-screen-composition",
    "cn-mobile-hybrid-webview",
    "cn-mobile-client-state",
    "cn-mobile-remote-state",
    "cn-mobile-networking",
    "cn-mobile-offline-sync",
    "cn-mobile-runtime-perf",
    "cn-mobile-app-lifecycle",
    "cn-mobile-error-ux",
    "cn-mobile-observability",
    "cn-mobile-security",
    "cn-mobile-a11y",
    "cn-mobile-feature-flags",
    "cn-mobile-scaling-evolution",
    "cn-mobile-architecture-diagram",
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

REQUIRED_TRIGGER_OWNERS = (
    "cn-mobile-design",
    "cn-mobile-client-state",
    "cn-mobile-remote-state",
    "cn-mobile-offline-sync",
    "cn-mobile-networking",
    "cn-mobile-hybrid-webview",
    "cn-mobile-ux-budget",
    "cn-mobile-screen-composition",
)

SEEDED_WITH_SKILL = (
    "offline-notes/with_skill.md",
    "consumer-feed/with_skill.md",
    "remote-vs-client-trap/with_skill.md",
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
        for owner in REQUIRED_TRIGGER_OWNERS:
            assert owner in routes, f"no positive trigger routes to {owner}"
        neg = [c for c in cases if not c.get("should_trigger")]
        assert len(neg) >= 1, "need negative trigger cases"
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
        ok(f"judge-controls.json — weak≤{hi_weak} / strong≥{lo_strong} bands disjoint")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"judge-controls.json: {exc}")
        fail(f"judge-controls.json ({exc})")


def check_self_containment() -> None:
    bad: list[str] = []
    skip_dirs = {".git", "node_modules"}
    for root, dirs, files in os.walk(PACK):
        dirs[:] = [d for d in dirs if d not in skip_dirs and not d.startswith(".")]
        for name in files:
            if not name.endswith((".md", ".json", ".py", ".txt")):
                continue
            path = os.path.join(root, name)
            rel = os.path.relpath(path, PACK)
            try:
                text = open(path, encoding="utf-8").read()
            except OSError:
                continue
            if HOME_PATH_RE.search(text):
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
        # also scan provider stubs
        prov = os.path.join(skill_dir, "references", "providers")
        if os.path.isdir(prov):
            for fn in os.listdir(prov):
                if not fn.endswith(".md"):
                    continue
                ptext = open(os.path.join(prov, fn), encoding="utf-8").read()
                if SCAFFOLD_RE.search(ptext):
                    failures.append(f"{entry}/providers/{fn}: scaffold")
                    fail(f"{entry}/providers/{fn} still has scaffold leftovers")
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
    path = os.path.join(SKILLS, "cn-mobile-design", "SKILL.md")
    try:
        text = open(path, encoding="utf-8").read()
        cited = set(re.findall(r"`(cn-[a-z0-9-]+)`", text))
        foreign = {
            c
            for c in cited
            if c.startswith("cn-fe-") or c.startswith("cn-agent-")
        }
        # allow mentioning distill only as non-route; fe/agent should not be primary routes
        assert not foreign, f"orchestrator cites foreign pack skills: {foreign}"
        for required in (
            "cn-mobile-client-state",
            "cn-mobile-remote-state",
            "cn-mobile-ux-budget",
            "cn-mobile-offline-sync",
            "cn-mobile-hybrid-webview",
            "cn-mobile-networking",
        ):
            assert required in cited, f"orchestrator missing {required}"
        ok(f"orchestrator routes — {len(cited)} cn-* citations, pack-local")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"orchestrator: {exc}")
        fail(f"orchestrator routes ({exc})")


def check_iteration_seed() -> None:
    """Seeded with-skill artifacts required; scored verdict optional until judged run."""
    missing = []
    for rel in SEEDED_WITH_SKILL:
        path = os.path.join(HERE, "iteration-1", rel)
        if not os.path.isfile(path):
            missing.append(rel)
    if missing:
        failures.append(f"iteration-1 seed missing: {missing}")
        fail(f"iteration-1 seed missing: {missing}")
        return
    verdict_p = os.path.join(HERE, "iteration-1", "verdict.json")
    if os.path.isfile(verdict_p):
        try:
            v = json.load(open(verdict_p, encoding="utf-8"))
            status = v.get("status")
            if status == "seeded":
                ok("iteration-1 — with-skill seeds present (verdict seeded, scores TBD)")
            else:
                # if scored, require with > baseline somewhere
                ex = v.get("exercises") or {}
                if ex:
                    for name, row in ex.items():
                        ws = row["with_skill"]["total"]
                        bl = row["baseline"]["total"]
                        assert ws > bl, f"{name}: with-skill should beat baseline"
                ok("iteration-1 verdict — scored exercises ok")
        except Exception as exc:  # noqa: BLE001
            failures.append(f"iteration-1 verdict: {exc}")
            fail(f"iteration-1 verdict ({exc})")
    else:
        ok("iteration-1 — with-skill seeds present (no scored verdict yet)")

    # iteration-2 scored post-distill contracts (optional until present)
    v2 = os.path.join(HERE, "iteration-2", "verdict.json")
    if os.path.isfile(v2):
        try:
            v = json.load(open(v2, encoding="utf-8"))
            assert v.get("status") == "scored", "iteration-2 status should be scored"
            ex = v.get("exercises") or {}
            assert ex, "iteration-2 exercises empty"
            for name, row in ex.items():
                ws = row["with_skill"]["total"]
                bl = row["baseline"]["total"]
                assert ws > bl, f"iteration-2 {name}: with-skill should beat baseline"
                for arm in ("with_skill", "baseline"):
                    art = os.path.join(HERE, "iteration-2", row[arm]["artifact"])
                    assert os.path.isfile(art), f"missing {art}"
            ok(
                f"iteration-2 verdict — {len(ex)} exercises, "
                f"mean Δ {v.get('summary', {}).get('mean_delta', '?')}"
            )
        except Exception as exc:  # noqa: BLE001
            failures.append(f"iteration-2 verdict: {exc}")
            fail(f"iteration-2 verdict ({exc})")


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
                # some hosts optional
                continue
            data = json.load(open(p, encoding="utf-8"))
            names.append(data.get("name"))
            versions.append(data.get("version"))
        if not versions:
            ok("manifests — none found (skipped)")
            return
        assert len(set(versions)) == 1, f"version drift {versions}"
        assert all(n and str(n).startswith("cn-") for n in names), names
        ok(f"manifests — name/version aligned ({versions[0]})")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"manifests: {exc}")
        fail(f"manifests ({exc})")


def main() -> int:
    print(f"{DIM}cn-mobile run_checks — pack root {PACK}{RESET}")
    check_evals_json()
    check_trigger_evals()
    check_judge_controls()
    check_self_containment()
    check_skills()
    check_orchestrator_routes()
    check_iteration_seed()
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
