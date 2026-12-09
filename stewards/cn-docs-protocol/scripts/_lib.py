"""Shared resolve for cn-docs-protocol Tier1 checkers."""
from __future__ import annotations

import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    try:
        import tomli as tomllib  # type: ignore
    except ModuleNotFoundError:
        tomllib = None  # type: ignore

DEFAULTS: dict[str, Any] = {
    "standing_paths": ["AGENTS.md"],
    "protocol_roots": ["docs/protocol"],
    "review_root": "docs/review",
    "artifact_root": "docs/design",
    "generated_root": "docs/generated",
    "unmanaged_globs": ["**/notes/**", "**/distill/**", "**/CHAT*"],
    # Research allowlist for research-skill / 纯研究读集. Empty = derive unmanaged_globs ∪ artifact_root/**
    "research_globs": [],
    "read_map_path": "docs/protocol/READ-MAP.md",
    "term_canon_path": "docs/protocol/glossary.md",
    "terminology_path": "",
    "decision_root": "",
    "budget_profile": "default",
    "promote_requires_human": True,
    "index": {"map": "docs/MAP.md", "status": "STATUS.md"},
}

REQUIRED_TOP = [
    "standing_paths",
    "protocol_roots",
    "review_root",
    "artifact_root",
    "generated_root",
    "read_map_path",
    "budget_profile",
    "promote_requires_human",
]

BUDGET_DEFAULT = {
    "standing_max_lines": 80,
    "protocol_page_max_lines": 500,
    "skill_entry_max_lines": 500,
}


@dataclass
class Resolved:
    repo: Path
    config_path: Path | None
    source: str  # "file" | "defaults"
    gaps: list[str] = field(default_factory=list)
    data: dict[str, Any] = field(default_factory=dict)

    def path(self, key: str) -> Path:
        if key == "map":
            return self.repo / self.data["index"]["map"]
        if key == "status":
            return self.repo / self.data["index"]["status"]
        return self.repo / self.data[key]


def _deep_merge(base: dict[str, Any], over: dict[str, Any]) -> dict[str, Any]:
    out = dict(base)
    for k, v in over.items():
        if k == "index" and isinstance(v, dict):
            merged = dict(base.get("index") or {})
            merged.update(v)
            out["index"] = merged
        else:
            out[k] = v
    return out


def _parse_scalar(raw: str) -> Any:
    s = raw.strip()
    if s in ("true", "false"):
        return s == "true"
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return s[1:-1]
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return []
        parts: list[str] = []
        buf = ""
        in_str = False
        quote = ""
        for ch in inner:
            if in_str:
                buf += ch
                if ch == quote:
                    in_str = False
                continue
            if ch in ('"', "'"):
                in_str = True
                quote = ch
                buf += ch
                continue
            if ch == ",":
                parts.append(buf.strip())
                buf = ""
                continue
            buf += ch
        if buf.strip():
            parts.append(buf.strip())
        return [_parse_scalar(p) for p in parts]
    return s


def _load_toml_minimal(text: str) -> dict[str, Any]:
    """Subset parser for docs.toml (tables, strings, bools, string arrays)."""
    data: dict[str, Any] = {}
    section: dict[str, Any] = data
    pending_key: str | None = None
    pending_buf: str = ""
    for line in text.splitlines():
        raw = line.split("#", 1)[0].strip()
        if pending_key is not None:
            pending_buf += " " + raw
            if "]" in raw:
                section[pending_key] = _parse_scalar(pending_buf)
                pending_key = None
                pending_buf = ""
            continue
        if not raw:
            continue
        if raw.startswith("[") and raw.endswith("]") and "=" not in raw:
            name = raw[1:-1].strip()
            section = {}
            data[name] = section
            continue
        if "=" not in raw:
            continue
        key, val = raw.split("=", 1)
        key = key.strip()
        val = val.strip()
        if val.startswith("[") and "]" not in val:
            pending_key = key
            pending_buf = val
            continue
        section[key] = _parse_scalar(val)
    return data


def load_toml(path: Path) -> dict[str, Any]:
    if tomllib is not None:
        with path.open("rb") as f:
            return tomllib.load(f)
    return _load_toml_minimal(path.read_text(encoding="utf-8"))


def resolve(repo: Path) -> Resolved:
    repo = repo.resolve()
    steward_dir = repo / ".steward"
    config_path = steward_dir / "docs.toml"
    gaps: list[str] = []

    if steward_dir.is_dir() and not any(steward_dir.iterdir()) and not config_path.exists():
        gaps.append("empty .steward/ without docs.toml → scaffold gap")

    if config_path.is_file():
        raw = load_toml(config_path)
        data = _deep_merge(DEFAULTS, raw)
        source = "file"
        for k in REQUIRED_TOP:
            if k not in raw and k not in DEFAULTS:
                gaps.append(f"missing key: {k}")
        idx = data.get("index") or {}
        if not idx.get("map"):
            gaps.append("index.map missing")
        if not idx.get("status"):
            gaps.append("index.status missing")
        if data.get("promote_requires_human") is False:
            gaps.append(
                "promote_requires_human=false (Forbidden as silent default; need ADR/comment)"
            )
        return Resolved(repo=repo, config_path=config_path, source=source, gaps=gaps, data=data)

    if steward_dir.is_dir():
        gaps.append(".steward/ exists but docs.toml missing → scaffold gap")
    else:
        gaps.append("no .steward/docs.toml (using shipped defaults; scaffold still recommended)")

    return Resolved(
        repo=repo,
        config_path=None,
        source="defaults",
        gaps=gaps,
        data=dict(DEFAULTS),
    )


def line_count(path: Path) -> int:
    if not path.is_file():
        return 0
    text = path.read_text(encoding="utf-8")
    if not text:
        return 0
    return text.count("\n") + (0 if text.endswith("\n") else 1)


def die_usage(msg: str) -> None:
    print(f"usage error: {msg}", file=sys.stderr)
    sys.exit(2)
