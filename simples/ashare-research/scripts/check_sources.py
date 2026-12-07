#!/usr/bin/env python3
"""Source-policy hard gates: deny-blacklist / require-high / cite-sync."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.domain import extract_urls, normalize_domain
from lib.paths import custom_root, env_repo_root, ticker_dir
from lib.policy import load_source_policy
from lib.yaml_lite import load_sources_yaml

BODY_FILES = ("brief.md", "thesis.md", "risks.md")


def _fail(msg: str) -> int:
    print(f"FAIL: {msg}", file=sys.stderr)
    return 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ticker", required=True)
    ap.add_argument("--root", type=Path, default=None)
    ap.add_argument("--deny-blacklist", action="store_true")
    ap.add_argument("--require-high", action="store_true")
    ap.add_argument("--cite-sync", action="store_true")
    ap.add_argument("--all", action="store_true", help="run all three gates")
    args = ap.parse_args()

    if not (args.deny_blacklist or args.require_high or args.cite_sync or args.all):
        print(
            "usage: check_sources.py --ticker CODE [--deny-blacklist] [--require-high] [--cite-sync] | --all",
            file=sys.stderr,
        )
        return 2
    if args.all:
        args.deny_blacklist = args.require_high = args.cite_sync = True

    repo = (args.root or env_repo_root()).resolve()
    custom = custom_root(repo)
    try:
        pol = load_source_policy(custom / "sources.toml", custom / "policy.toml")
    except FileNotFoundError as e:
        return _fail(str(e))

    tdir = ticker_dir(repo, args.ticker)
    sources_path = tdir / "sources.yaml"
    if not sources_path.is_file():
        return _fail(f"missing {sources_path}")

    sources = load_sources_yaml(sources_path)
    items = sources.get("items") or []
    if not items:
        return _fail("sources.yaml has no items")

    # Recompute / validate domains + policy tiers
    for i, item in enumerate(items):
        url = item.get("url") or ""
        claimed = normalize_domain(item.get("domain") or "")
        actual = normalize_domain(url)
        if not actual:
            return _fail(f"items[{i}]: unparseable url `{url}`")
        if claimed and claimed != actual:
            return _fail(f"items[{i}]: domain mismatch claimed={claimed} actual={actual}")
        policy_tier = pol.tier_for(actual)
        claimed_tier = item.get("tier")
        # Authors must not claim higher than policy; unlisted cannot be high/mid
        rank = {"high": 3, "mid": 2, "low": 1, "unlisted": 0}
        if claimed_tier not in rank:
            return _fail(f"items[{i}]: bad tier `{claimed_tier}`")
        if policy_tier == "unlisted" and claimed_tier in ("high", "mid"):
            return _fail(
                f"items[{i}]: domain {actual} is unlisted; cannot claim tier={claimed_tier}"
            )
        if policy_tier != "unlisted" and rank[claimed_tier] > rank[policy_tier]:
            return _fail(
                f"items[{i}]: claimed tier={claimed_tier} > policy tier={policy_tier} for {actual}"
            )
        if claimed_tier == "low" and item.get("role") != "supplement":
            return _fail(f"items[{i}]: low tier must use role: supplement")

    if args.deny_blacklist and pol.deny_blacklist:
        # sources.yaml
        for i, item in enumerate(items):
            d = normalize_domain(item.get("url") or "") or ""
            if pol.is_blacklisted(d):
                return _fail(f"blacklist hit in sources.yaml items[{i}]: {d}")
        # body files (even if not in yaml)
        for name in BODY_FILES:
            p = tdir / name
            if not p.is_file():
                continue
            for url in extract_urls(p.read_text(encoding="utf-8")):
                d = normalize_domain(url)
                if d and pol.is_blacklisted(d):
                    return _fail(f"blacklist hit in {name}: {d} ({url})")

    if args.require_high and pol.require_high_for_complete:
        highs = [it for it in items if it.get("tier") == "high"]
        if not highs:
            return _fail("require-high: need ≥1 source with tier: high to claim complete")
        # unlisted cannot independently complete — already enforced by lacking high

    if args.cite_sync:
        listed_domains = set()
        listed_urls = set()
        for it in items:
            u = (it.get("url") or "").rstrip("/")
            listed_urls.add(u)
            d = normalize_domain(it.get("url") or "")
            if d:
                listed_domains.add(d)
        for name in BODY_FILES:
            p = tdir / name
            if not p.is_file():
                continue
            text = p.read_text(encoding="utf-8")
            for url in extract_urls(text):
                d = normalize_domain(url)
                u = url.rstrip("/")
                if u not in listed_urls and (d not in listed_domains):
                    return _fail(f"cite-sync: {name} cites {url} not in sources.yaml")

    print(f"OK: sources gates for {args.ticker}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
