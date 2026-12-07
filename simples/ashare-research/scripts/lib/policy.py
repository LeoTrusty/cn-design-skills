from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from .domain import domain_in_list, normalize_domain

try:
    import tomllib  # py311+
except ModuleNotFoundError:  # pragma: no cover
    tomllib = None

FORBIDDEN_GATE_FALSE = ("deny_blacklist", "require_high_for_complete")


@dataclass
class SourcePolicy:
    blacklist: list[str] = field(default_factory=list)
    high: list[str] = field(default_factory=list)
    mid: list[str] = field(default_factory=list)
    low: list[str] = field(default_factory=list)
    suffix_rules: bool = True
    deny_blacklist: bool = True
    require_high_for_complete: bool = True
    path: Path | None = None

    def tier_for(self, domain: str) -> str:
        d = normalize_domain(domain) or ""
        if domain_in_list(d, self.high, self.suffix_rules):
            return "high"
        if domain_in_list(d, self.mid, self.suffix_rules):
            return "mid"
        if domain_in_list(d, self.low, self.suffix_rules):
            return "low"
        return "unlisted"

    def is_blacklisted(self, domain: str) -> bool:
        return domain_in_list(domain, self.blacklist, self.suffix_rules)


def _parse_toml_subset(text: str) -> dict:
    """Minimal TOML subset for our sources.toml / policy.toml shape."""
    root: dict = {}
    section: dict | None = None
    section_name: str | None = None
    pending_key: str | None = None
    pending_list: list | None = None

    def ensure_section(name: str) -> dict:
        cur = root
        for part in name.split("."):
            cur = cur.setdefault(part, {})
        return cur

    for raw in text.splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            if pending_key and pending_list is not None and section is not None:
                section[pending_key] = pending_list
            pending_key = None
            pending_list = None
            section_name = stripped[1:-1].strip()
            section = ensure_section(section_name)
            continue
        if pending_list is not None:
            if stripped == "]":
                assert section is not None and pending_key is not None
                section[pending_key] = pending_list
                pending_key = None
                pending_list = None
                continue
            val = stripped.rstrip(",")
            if val.startswith('"') and val.endswith('"'):
                pending_list.append(val[1:-1])
            continue
        if "=" not in stripped:
            continue
        key, rhs = stripped.split("=", 1)
        key = key.strip()
        rhs = rhs.strip()
        target = section if section is not None else root
        if rhs == "[":
            pending_key = key
            pending_list = []
            continue
        if rhs.startswith("[") and rhs.endswith("]"):
            inner = rhs[1:-1].strip()
            if not inner:
                target[key] = []
            else:
                items = []
                for part in inner.split(","):
                    part = part.strip()
                    if part.startswith('"') and part.endswith('"'):
                        items.append(part[1:-1])
                    elif part:
                        items.append(part)
                target[key] = items
            continue
        if rhs in ("true", "false"):
            target[key] = rhs == "true"
        elif rhs.startswith('"') and rhs.endswith('"'):
            target[key] = rhs[1:-1]
        else:
            target[key] = rhs
    if pending_key and pending_list is not None and section is not None:
        section[pending_key] = pending_list
    return root


def _load_toml(path: Path) -> dict:
    data = path.read_bytes()
    if tomllib is not None:
        return tomllib.loads(data.decode("utf-8"))
    try:
        import tomli  # type: ignore
        return tomli.loads(data.decode("utf-8"))
    except ModuleNotFoundError:
        return _parse_toml_subset(data.decode("utf-8"))


def load_source_policy(custom_sources: Path, custom_policy: Path | None = None) -> SourcePolicy:
    if not custom_sources.is_file():
        raise FileNotFoundError(
            f"missing source policy: {custom_sources} — run /research-setup first"
        )
    raw = _load_toml(custom_sources)
    pol = SourcePolicy(path=custom_sources)
    bl = raw.get("blacklist") or {}
    pol.blacklist = list(bl.get("domains") or [])
    pr = raw.get("priority") or {}
    pol.high = list(pr.get("high") or [])
    pol.mid = list(pr.get("mid") or [])
    pol.low = list(pr.get("low") or [])
    matching = raw.get("matching") or {}
    pol.suffix_rules = bool(matching.get("suffix_rules", True))
    gates = raw.get("gates") or {}
    if custom_policy and custom_policy.is_file():
        prow = _load_toml(custom_policy)
        gates = {**gates, **(prow.get("gates") or {})}
    for key in FORBIDDEN_GATE_FALSE:
        if key in gates and gates[key] is False:
            raise SystemExit(
                f"forbidden overlay: gates.{key}=false in {custom_sources}"
                + (f" or {custom_policy}" if custom_policy else "")
            )
    pol.deny_blacklist = bool(gates.get("deny_blacklist", True))
    pol.require_high_for_complete = bool(gates.get("require_high_for_complete", True))
    return pol
