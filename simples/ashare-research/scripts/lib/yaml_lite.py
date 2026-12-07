from __future__ import annotations

"""Minimal YAML subset reader/writer for sources.yaml contract.

Supports:
  ticker: "600519"
  items:
    - url: "..."
      domain: "..."
      tier: high
      role: primary
      used_in: [brief, thesis]
      evidence_ref: "evidence/x.pdf"   # optional
"""

from pathlib import Path
from typing import Any


def _parse_scalar(raw: str) -> Any:
    s = raw.strip()
    if s.startswith('"') and s.endswith('"'):
        return s[1:-1]
    if s.startswith("'") and s.endswith("'"):
        return s[1:-1]
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(p) for p in inner.split(",")]
    if s in ("true", "false"):
        return s == "true"
    if s in ("null", "~", ""):
        return None
    return s


def load_sources_yaml(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    data: dict[str, Any] = {"items": []}
    current: dict[str, Any] | None = None
    for line in text.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()
        if indent == 0 and stripped.startswith("ticker:"):
            data["ticker"] = _parse_scalar(stripped.split(":", 1)[1])
            continue
        if indent == 0 and stripped.startswith("items:"):
            continue
        if stripped.startswith("- "):
            if current:
                data["items"].append(current)
            current = {}
            rest = stripped[2:]
            if ":" in rest:
                k, v = rest.split(":", 1)
                current[k.strip()] = _parse_scalar(v)
            continue
        if current is not None and ":" in stripped:
            k, v = stripped.split(":", 1)
            current[k.strip()] = _parse_scalar(v)
    if current:
        data["items"].append(current)
    return data


def dump_sources_yaml(data: dict[str, Any]) -> str:
    lines = [
        f'ticker: "{data.get("ticker", "")}"',
        "items:",
    ]
    for item in data.get("items") or []:
        lines.append(f'  - url: "{item.get("url", "")}"')
        lines.append(f'    domain: "{item.get("domain", "")}"')
        lines.append(f'    tier: {item.get("tier", "unlisted")}')
        lines.append(f'    role: {item.get("role", "supplement")}')
        used = item.get("used_in") or []
        used_s = ", ".join(str(u) for u in used)
        lines.append(f"    used_in: [{used_s}]")
        if item.get("evidence_ref"):
            lines.append(f'    evidence_ref: "{item["evidence_ref"]}"')
    lines.append("")
    return "\n".join(lines)
