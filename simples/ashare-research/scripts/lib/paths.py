from __future__ import annotations

import os
import re
from pathlib import Path


def find_repo_root(start: Path | None = None) -> Path:
    """Walk up until we find a directory that can host _research / .research."""
    cur = (start or Path.cwd()).resolve()
    for p in [cur, *cur.parents]:
        if (p / "_research" / "config.toml").is_file():
            return p
        if (p / "_research").is_dir() or (p / ".research").is_dir():
            return p
    return cur


def package_root() -> Path:
    """Shipped package root (skills/templates/schema live here).

    When scripts are copied into `_research/scripts/`, prefer
    `package_root` from `_research/config.toml`.
    """
    here = Path(__file__).resolve()
    # Prefer config pointer when running from install-state copy
    for p in [here, *here.parents]:
        cfg = p / "_research" / "config.toml"
        if not cfg.is_file() and p.name == "_research":
            cfg = p / "config.toml"
        if cfg.is_file():
            text = cfg.read_text(encoding="utf-8")
            m = re.search(r'^package_root\s*=\s*"([^"]+)"', text, re.M)
            if m:
                return Path(m.group(1))
        # stop at repo-ish boundary
        if (p / ".git").exists():
            break
    # Dev: scripts/lib/paths.py → package root is parents[2]
    return here.parents[2]


def research_root(repo: Path) -> Path:
    return repo / ".research"


def ticker_dir(repo: Path, ticker: str) -> Path:
    return research_root(repo) / ticker


def install_state_root(repo: Path) -> Path:
    return repo / "_research"


def custom_root(repo: Path) -> Path:
    return install_state_root(repo) / "custom"


def env_repo_root() -> Path:
    override = os.environ.get("ASHARE_RESEARCH_ROOT")
    if override:
        return Path(override).resolve()
    return find_repo_root()
