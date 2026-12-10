#!/usr/bin/env python3
"""Check explore run artifacts. Exit 1 on structure fail; 2 on usage."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from _lib import resolve  # noqa: E402

REQUIRED_FILES = (
    "channel-report.md",
    "candidate-map.md",
    "landscape-brief.md",
)
STATUS_WORDS = ("OK", "EMPTY_SOURCE", "UNREACHABLE", "SKIPPED", "CONFIG_ERROR")
FETCH_METHODS = frozenset({"webbridge", "direct", "mixed", "none"})
FETCH_METHOD_RE = re.compile(
    r"(?im)^\s*fetch_method\s*:\s*(webbridge|direct|mixed|none)\s*$"
)
AXIS_RE = re.compile(r"^#{2,3}\s*.*发散轴", re.M)
CAND_RE = re.compile(r"^#{2,3}\s*.*候选", re.M)
CHAN_RE = re.compile(r"^#{2,3}\s*.*通道", re.M)
PLACEHOLDER_RE = re.compile(r"\{\{[^}]+\}\}")
TBD_RE = re.compile(r"(?<![`\w])(TBD|待确认)(?![`\w])")
FENCE_RE = re.compile(r"```.*?```", re.S)


def _strip_fences(text: str) -> str:
    return FENCE_RE.sub("", text)


def _candidate_rows(text: str) -> int:
    rows = 0
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        if re.match(r"^\|\s*-+", s):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if not cells:
            continue
        head = cells[0].lower()
        if head in {"候选", "candidate", "name", "名称"}:
            continue
        if all(not c for c in cells):
            continue
        rows += 1
    # also count markdown list candidates if no table
    if rows == 0:
        for line in text.splitlines():
            if re.match(r"^\s*[-*]\s+\S", line):
                rows += 1
    return rows


def _channel_ok(text: str, skip: list[str]) -> list[str]:
    errs: list[str] = []
    upper = text.upper()
    need_local = "local" not in skip
    need_net = "network" not in skip
    if need_local and "LOCAL" not in upper:
        errs.append("channel-report missing local section/mention")
    if need_net and "NETWORK" not in upper:
        errs.append("channel-report missing network section/mention")
    found_status = any(w in text for w in STATUS_WORDS)
    if not found_status:
        errs.append(
            "channel-report missing status token "
            "(OK|EMPTY_SOURCE|UNREACHABLE|SKIPPED|CONFIG_ERROR)"
        )
    if need_net:
        m = FETCH_METHOD_RE.search(text)
        if not m:
            errs.append(
                "channel-report missing fetch_method: "
                "webbridge|direct|mixed|none (required when network not skipped)"
            )
        elif m.group(1).lower() not in FETCH_METHODS:
            errs.append(f"illegal fetch_method: {m.group(1)!r}")
    for ch in skip:
        if ch.upper() not in upper and "SKIPPED" not in text:
            errs.append(f"skip_channels includes {ch} but report lacks SKIPPED/{ch}")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path, default=Path.cwd())
    ap.add_argument("--slug", required=True, help="run slug under output_root")
    args = ap.parse_args()
    repo = args.repo.resolve()
    if not repo.is_dir():
        print(f"usage error: not a directory: {repo}", file=sys.stderr)
        return 2
    slug = args.slug.strip()
    if not slug or "/" in slug or ".." in slug:
        print("usage error: invalid slug", file=sys.stderr)
        return 2

    r = resolve(repo)
    if r.errors:
        print("config errors:")
        for e in r.errors:
            print(f"  - {e}")
        return 1

    out_dir = Path(r.data["_output_root_resolved"]) / slug
    problems: list[str] = []
    if not out_dir.is_dir():
        problems.append(f"missing output dir: {out_dir}")
        for p in problems:
            print(f"FAIL: {p}")
        return 1

    bodies: dict[str, str] = {}
    for name in REQUIRED_FILES:
        path = out_dir / name
        if not path.is_file():
            problems.append(f"missing file: {path}")
            continue
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            problems.append(f"empty file: {path}")
        bodies[name] = text

    if "channel-report.md" in bodies:
        problems.extend(_channel_ok(bodies["channel-report.md"], r.data["skip_channels"]))

    if "candidate-map.md" in bodies:
        n = _candidate_rows(bodies["candidate-map.md"])
        cap = int(r.data["max_candidates"])
        if n > cap:
            problems.append(f"candidate-map rows {n} > max_candidates {cap}")

    if "landscape-brief.md" in bodies:
        brief = bodies["landscape-brief.md"]
        # first ## heading
        first_h2 = None
        for line in brief.splitlines():
            if line.startswith("## ") and not line.startswith("###"):
                first_h2 = line[3:].strip()
                break
        if first_h2 not in ("摘要", "Summary"):
            problems.append(
                f"landscape-brief first ## must be 摘要|Summary, got {first_h2!r}"
            )
        if not AXIS_RE.search(brief):
            problems.append("landscape-brief missing 发散轴 heading")
        if not CAND_RE.search(brief):
            problems.append("landscape-brief missing 候选 heading")
        if not CHAN_RE.search(brief):
            problems.append("landscape-brief missing 通道 heading")
        prose = _strip_fences(brief)
        if PLACEHOLDER_RE.search(prose):
            problems.append("landscape-brief has {{placeholder}} leftovers")
        if TBD_RE.search(prose):
            problems.append("landscape-brief has TBD/待确认 in prose")

    if problems:
        for p in problems:
            print(f"FAIL: {p}")
        return 1

    print(f"OK: {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
