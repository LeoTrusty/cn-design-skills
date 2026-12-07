#!/usr/bin/env python3
"""Run fixture smoke: good=0, traps=1, setup preserves custom."""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "fixtures"


def run(cmd: list[str]) -> int:
    print("+", " ".join(cmd))
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.stdout.strip():
        print(p.stdout.strip())
    if p.stderr.strip():
        print(p.stderr.strip())
    return p.returncode


def main() -> int:
    demo = Path(tempfile.mkdtemp(prefix="ashare-smoke-"))
    print("demo", demo)
    if run([sys.executable, str(ROOT / "scripts/research_setup.py"), "--root", str(demo)]) != 0:
        return 1
    shutil.copytree(FIX / "good-600519", demo / ".research" / "600519")
    scripts = demo / "_research" / "scripts"
    if run([sys.executable, str(scripts / "check_artifacts.py"), "--root", str(demo), "--ticker", "600519", "--stage", "review"]) != 0:
        return 1
    if run([sys.executable, str(scripts / "check_sources.py"), "--root", str(demo), "--ticker", "600519", "--all"]) != 0:
        return 1
    for name, ticker in (
        ("trap-blacklist", "000000"),
        ("trap-low-only", "000001"),
        ("trap-cite-sync", "000002"),
    ):
        tdir = demo / ".research" / ticker
        if tdir.exists():
            shutil.rmtree(tdir)
        shutil.copytree(FIX / name, tdir)
        if run([sys.executable, str(scripts / "check_sources.py"), "--root", str(demo), "--ticker", ticker, "--all"]) != 1:
            print(f"expected fail for {name}", file=sys.stderr)
            return 1
    custom = demo / "_research" / "custom" / "sources.toml"
    custom.write_text(custom.read_text(encoding="utf-8") + "
# team-mark
", encoding="utf-8")
    if run([sys.executable, str(ROOT / "scripts/research_setup.py"), "--root", str(demo)]) != 0:
        return 1
    if "# team-mark" not in custom.read_text(encoding="utf-8"):
        print("custom wiped", file=sys.stderr)
        return 1
    print("SMOKE OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
