#!/usr/bin/env python3
"""Structural gate for .research/<ticker>/ stage artifacts."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.paths import env_repo_root, package_root, ticker_dir

STAGE_REQUIRED = {
    "brief": ["brief.md", "sources.yaml"],
    "thesis": ["brief.md", "sources.yaml", "thesis.md"],
    "risks": ["brief.md", "sources.yaml", "thesis.md", "risks.md"],
    "review": ["brief.md", "sources.yaml", "thesis.md", "risks.md", "review.md"],
}

TEMPLATE_MARKERS = ("{{", "TODO_FILL", "REPLACE_ME")
FIRST_H2_OK = ("摘要", "Summary")


def _fail(msg: str) -> int:
    print(f"FAIL: {msg}", file=sys.stderr)
    return 1


def check_md(path: Path) -> list[str]:
    errs: list[str] = []
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        errs.append(f"{path.name}: empty")
        return errs
    for m in TEMPLATE_MARKERS:
        if m in text:
            errs.append(f"{path.name}: template leftover `{m}`")
    # first ## heading
    m = re.search(r"^##\s+(.+)$", text, re.MULTILINE)
    if not m:
        errs.append(f"{path.name}: missing ## heading")
    else:
        title = m.group(1).strip()
        if not any(title == ok or title.startswith(ok) for ok in FIRST_H2_OK):
            errs.append(f"{path.name}: first ## must be 摘要/Summary, got `{title}`")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ticker", required=True)
    ap.add_argument("--stage", choices=list(STAGE_REQUIRED), required=True)
    ap.add_argument("--root", type=Path, default=None)
    args = ap.parse_args()
    if not args.ticker:
        print("usage: check_artifacts.py --ticker CODE --stage STAGE", file=sys.stderr)
        return 2

    repo = (args.root or env_repo_root()).resolve()
    tdir = ticker_dir(repo, args.ticker)
    if not tdir.is_dir():
        return _fail(f"missing artifact dir {tdir}")

    dag_path = package_root() / "schema" / "artifact-dag.json"
    if dag_path.is_file():
        json.loads(dag_path.read_text(encoding="utf-8"))

    errs: list[str] = []
    for rel in STAGE_REQUIRED[args.stage]:
        p = tdir / rel
        if not p.is_file():
            errs.append(f"missing required file: {rel}")
            continue
        if p.suffix == ".md":
            errs.extend(check_md(p))
        elif p.stat().st_size == 0:
            errs.append(f"{rel}: empty")

    if errs:
        for e in errs:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"OK: artifacts for {args.ticker} stage={args.stage}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
