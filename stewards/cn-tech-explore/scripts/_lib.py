"""Shared resolve for cn-tech-explore."""
from __future__ import annotations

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

STEWARD_ROOT = Path(__file__).resolve().parents[1]
ASSETS = STEWARD_ROOT / "assets"
SHIPPED_NETWORK_DEFAULT = ASSETS / "network-seeds.default.md"
SHIPPED_FETCH_TALK = ASSETS / "network-fetch-talk.default.md"
SHIPPED_TOML_EXAMPLE = ASSETS / "explore.toml.example"
SHIPPED_LOCAL_ARTICLES_EXAMPLE = ASSETS / "local-articles.example.md"
SHIPPED_LOCAL_REPOS_EXAMPLE = ASSETS / "local-repos.example.md"

ALLOWED_SKIP = frozenset({"local", "network"})
ALLOWED_FETCH_MODES = frozenset(
    {"webbridge_then_direct", "webbridge_only", "direct_only"}
)

DEFAULTS: dict[str, Any] = {
    "local_articles_md": ".steward/explore/local-articles.md",
    # string | string[] accepted in toml; resolve normalizes to list[str]
    "local_repos_md": ".steward/explore/local-repos.md",
    "network_seeds_md": ".steward/explore/network-seeds.md",
    "output_root": ".steward/explore/out",
    "skip_channels": [],
    "max_candidates": 12,
    "config_path": ".steward/explore.toml",
    "network_fetch_mode": "webbridge_then_direct",
    "webbridge_skill": "kimi-webbridge",  # rare override; daemon addr is NOT a key — companion finds it
    "network_fetch_talk": "",  # empty → shipped default md
    "network_policy_facts": [],
    "network_before": "",  # lifecycle seam; empty = no-op
}


@dataclass
class Resolved:
    repo: Path
    config_path: Path | None
    source: str  # "file" | "defaults"
    gaps: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    data: dict[str, Any] = field(default_factory=dict)
    network_seeds_source: str = "project"  # project | shipped-default | missing
    network_fetch_talk_source: str = "shipped-default"  # shipped-default | file | literal
    created: list[str] = field(default_factory=list)


def _parse_toml(path: Path) -> dict[str, Any]:
    if tomllib is None:
        raise RuntimeError("tomllib/tomli required to parse explore.toml")
    with path.open("rb") as f:
        raw = tomllib.load(f)
    return dict(raw) if isinstance(raw, dict) else {}


def _resolve_dual_mode_path(repo: Path, value: str) -> tuple[str, Path | None, str]:
    """Return (kind, path_or_none, text_or_empty). kind: file|literal|empty."""
    s = (value or "").strip()
    if not s:
        return "empty", None, ""
    if s.startswith("file:"):
        rel = s[5:].strip()
        p = Path(rel)
        if not p.is_absolute():
            p = repo / rel
        return "file", p, ""
    return "literal", None, s


def _copy_if_missing(src: Path, dest: Path) -> bool:
    """Copy src → dest if dest missing. Returns True if created."""
    if dest.is_file():
        return False
    if not src.is_file():
        return False
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
    return True


def _normalize_path_list(value: Any, *, key: str, errors: list[str]) -> list[str]:
    """Accept string or string[]; return non-empty relative/absolute path strings."""
    if isinstance(value, str):
        items = [value]
    elif isinstance(value, list):
        items = list(value)
    else:
        errors.append(f"{key} must be string or array of strings")
        return []
    out: list[str] = []
    for i, raw in enumerate(items):
        if not isinstance(raw, str):
            errors.append(f"{key}[{i}] must be string")
            continue
        s = raw.strip()
        if not s:
            errors.append(f"{key}[{i}] empty")
            continue
        out.append(s)
    if not out:
        errors.append(f"{key} resolved to empty list")
    return out


def _resolve_repo_relative_paths(repo: Path, rels: list[str]) -> list[str]:
    """Map configured paths to absolute strings (repo-relative if not absolute)."""
    resolved: list[str] = []
    for rel in rels:
        p = Path(rel)
        if not p.is_absolute():
            p = repo / rel
        resolved.append(str(p))
    return resolved


def ensure_project_config(repo: Path) -> list[str]:
    """Create missing project overlay from shipped examples. Never overwrite.

    Materializes `.steward/explore.toml`, local list stubs, and
    `network-seeds.md` (from shipped default) when absent. Does not wipe `out/`.
    """
    repo = repo.resolve()
    created: list[str] = []
    (repo / ".steward" / "explore").mkdir(parents=True, exist_ok=True)

    toml_dest = repo / DEFAULTS["config_path"]
    if _copy_if_missing(SHIPPED_TOML_EXAMPLE, toml_dest):
        created.append(DEFAULTS["config_path"])

    articles = DEFAULTS["local_articles_md"]
    if _copy_if_missing(SHIPPED_LOCAL_ARTICLES_EXAMPLE, repo / articles):
        created.append(articles)

    # Default single entry path only; project arrays are user overlay.
    repos = DEFAULTS["local_repos_md"]
    if isinstance(repos, str) and _copy_if_missing(SHIPPED_LOCAL_REPOS_EXAMPLE, repo / repos):
        created.append(repos)

    seeds = DEFAULTS["network_seeds_md"]
    if _copy_if_missing(SHIPPED_NETWORK_DEFAULT, repo / seeds):
        created.append(seeds)

    return created


def resolve(repo: Path, *, ensure: bool = True) -> Resolved:
    repo = repo.resolve()
    created: list[str] = []
    if ensure:
        created = ensure_project_config(repo)

    cfg = repo / DEFAULTS["config_path"]
    data = dict(DEFAULTS)
    source = "defaults"
    config_path: Path | None = None
    gaps: list[str] = []
    errors: list[str] = []

    if cfg.is_file():
        try:
            over = _parse_toml(cfg)
        except Exception as e:  # noqa: BLE001
            errors.append(f"toml_parse: {e}")
            over = {}
        for k, v in over.items():
            if k in DEFAULTS:
                data[k] = v
        source = "file"
        config_path = cfg
    else:
        # Only when --no-ensure or example asset missing
        gaps.append("no .steward/explore.toml (using shipped defaults; not a scaffold gap)")
        if ensure and not SHIPPED_TOML_EXAMPLE.is_file():
            errors.append("ensure wanted but assets/explore.toml.example missing")

    # skip_channels
    if not isinstance(data["skip_channels"], list):
        errors.append("skip_channels must be an array")
        data["skip_channels"] = []
    skip = [str(x) for x in data["skip_channels"]]
    bad = [x for x in skip if x not in ALLOWED_SKIP]
    if bad:
        errors.append(f"illegal skip_channels: {bad}")
    data["skip_channels"] = skip

    # max_candidates
    try:
        data["max_candidates"] = int(data["max_candidates"])
    except (TypeError, ValueError):
        errors.append("max_candidates must be int")
        data["max_candidates"] = 12
    if data["max_candidates"] < 1:
        errors.append("max_candidates must be >= 1")

    # network_fetch_mode
    mode = str(data.get("network_fetch_mode") or "").strip()
    if mode not in ALLOWED_FETCH_MODES:
        errors.append(
            f"illegal network_fetch_mode: {mode!r} "
            f"(want {sorted(ALLOWED_FETCH_MODES)})"
        )
        mode = "webbridge_then_direct"
    data["network_fetch_mode"] = mode

    data["webbridge_skill"] = str(data.get("webbridge_skill") or "kimi-webbridge")

    # network_policy_facts
    facts = data.get("network_policy_facts") or []
    if not isinstance(facts, list):
        errors.append("network_policy_facts must be an array")
        facts = []
    data["network_policy_facts"] = [str(x) for x in facts]

    data["network_before"] = str(data.get("network_before") or "")

    for key in (
        "local_articles_md",
        "network_seeds_md",
        "output_root",
        "config_path",
    ):
        data[key] = str(data[key])

    data["local_repos_md"] = _normalize_path_list(
        data.get("local_repos_md"), key="local_repos_md", errors=errors
    )

    # network seeds
    network_path = repo / data["network_seeds_md"]
    network_seeds_source = "project"

    def _has_seed_items(path: Path) -> bool:
        if not path.is_file():
            return False
        for line in path.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s.startswith("- ") or s.startswith("* "):
                return True
        return False

    if _has_seed_items(network_path):
        data["_network_seeds_resolved"] = str(network_path)
    elif SHIPPED_NETWORK_DEFAULT.is_file():
        network_seeds_source = "shipped-default"
        data["_network_seeds_resolved"] = str(SHIPPED_NETWORK_DEFAULT)
        if network_path.is_file():
            gaps.append("network_seeds_md has no list items; using shipped default")
    else:
        network_seeds_source = "missing"
        data["_network_seeds_resolved"] = ""
        gaps.append("network seeds missing and no shipped default")

    # network_fetch_talk dual-mode
    talk_raw = str(data.get("network_fetch_talk") or "")
    kind, talk_path, talk_literal = _resolve_dual_mode_path(repo, talk_raw)
    network_fetch_talk_source = "shipped-default"
    if kind == "file":
        assert talk_path is not None
        if talk_path.is_file():
            network_fetch_talk_source = "file"
            data["_network_fetch_talk_resolved"] = str(talk_path)
            data["_network_fetch_talk_text"] = talk_path.read_text(encoding="utf-8")
        else:
            errors.append(f"network_fetch_talk file missing: {talk_path}")
            data["_network_fetch_talk_resolved"] = str(SHIPPED_FETCH_TALK)
            data["_network_fetch_talk_text"] = (
                SHIPPED_FETCH_TALK.read_text(encoding="utf-8")
                if SHIPPED_FETCH_TALK.is_file()
                else ""
            )
            network_fetch_talk_source = "shipped-default"
    elif kind == "literal":
        network_fetch_talk_source = "literal"
        data["_network_fetch_talk_resolved"] = ""
        data["_network_fetch_talk_text"] = talk_literal
    else:
        network_fetch_talk_source = "shipped-default"
        data["_network_fetch_talk_resolved"] = str(SHIPPED_FETCH_TALK)
        data["_network_fetch_talk_text"] = (
            SHIPPED_FETCH_TALK.read_text(encoding="utf-8")
            if SHIPPED_FETCH_TALK.is_file()
            else ""
        )
        if not SHIPPED_FETCH_TALK.is_file():
            gaps.append("shipped network-fetch-talk.default.md missing")

    # network_before dual-mode (seam)
    nb_kind, nb_path, nb_lit = _resolve_dual_mode_path(
        repo, str(data.get("network_before") or "")
    )
    if nb_kind == "file" and nb_path is not None:
        if nb_path.is_file():
            data["_network_before_text"] = nb_path.read_text(encoding="utf-8")
        else:
            errors.append(f"network_before file missing: {nb_path}")
            data["_network_before_text"] = ""
    elif nb_kind == "literal":
        data["_network_before_text"] = nb_lit
    else:
        data["_network_before_text"] = ""

    data["_local_articles_resolved"] = str(repo / data["local_articles_md"])
    data["_local_repos_resolved"] = _resolve_repo_relative_paths(
        repo, data["local_repos_md"]
    )
    data["_output_root_resolved"] = str(repo / data["output_root"])

    return Resolved(
        repo=repo,
        config_path=config_path,
        source=source,
        gaps=gaps,
        errors=errors,
        data=data,
        network_seeds_source=network_seeds_source,
        network_fetch_talk_source=network_fetch_talk_source,
        created=created,
    )
