#!/usr/bin/env python3
"""Print the next stage after a completed one (stage-stop orchestration helper)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.paths import env_repo_root, ticker_dir

ORDER = ["brief", "thesis", "risks", "review"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ticker", required=True)
    ap.add_argument("--after", choices=ORDER, required=True)
    ap.add_argument("--root", type=Path, default=None)
    args = ap.parse_args()

    repo = (args.root or env_repo_root()).resolve()
    tdir = ticker_dir(repo, args.ticker)
    idx = ORDER.index(args.after)
    if idx >= len(ORDER) - 1:
        nxt = None
    else:
        nxt = ORDER[idx + 1]

    meta = tdir / ".meta"
    meta.mkdir(parents=True, exist_ok=True)
    resume = {
        "ticker": args.ticker,
        "completed": args.after,
        "next": nxt,
        "mode": "stage_stop",
    }
    (meta / "resume.json").write_text(json.dumps(resume, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if nxt:
        print(f"next: /research-{nxt} --ticker {args.ticker}")
    else:
        print("next: stop (pipeline complete pending human release if any)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
