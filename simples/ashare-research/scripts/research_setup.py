#!/usr/bin/env python3
"""Write layer-1 install-state; seed/migrate layer-2 custom; never wipe artifacts."""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.paths import custom_root, env_repo_root, install_state_root, package_root


CONFIG_TOML = """# ashare-research install-state (layer 1) — rebuildable via /research-setup
package_root = "{package_root}"
artifacts_root = ".research"
custom_root = "_research/custom"
schema_root = "_research/schema"

[resolve]
entrypoint = "_research/scripts/resolve_config.py"
"""


def _copy_scripts(dst: Path, pkg: Path) -> None:
    src = pkg / "scripts"
    dst.mkdir(parents=True, exist_ok=True)
    for name in (
        "resolve_config.py",
        "check_artifacts.py",
        "check_sources.py",
        "next_stage.py",
        "research_setup.py",
    ):
        shutil.copy2(src / name, dst / name)
    lib_src = src / "lib"
    lib_dst = dst / "lib"
    if lib_dst.exists():
        shutil.rmtree(lib_dst)
    shutil.copytree(lib_src, lib_dst)


def main() -> int:
    ap = argparse.ArgumentParser(description="ashare-research setup (upgrade-safe)")
    ap.add_argument("--root", type=Path, default=None, help="project repo root")
    ap.add_argument("--force-custom-seed", action="store_true", help="only if custom missing")
    args = ap.parse_args()

    repo = (args.root or env_repo_root()).resolve()
    pkg = package_root()
    ist = install_state_root(repo)
    custom = custom_root(repo)

    # NEVER delete custom or .research
    for forbidden in (custom, repo / ".research"):
        if forbidden.exists() and forbidden.is_file():
            print(f"error: refusing to treat file as directory: {forbidden}", file=sys.stderr)
            return 1

    ist.mkdir(parents=True, exist_ok=True)
    (ist / "config.toml").write_text(
        CONFIG_TOML.format(package_root=str(pkg)), encoding="utf-8"
    )

    schema_dst = ist / "schema"
    schema_dst.mkdir(parents=True, exist_ok=True)
    for f in (pkg / "schema").glob("*"):
        if f.is_file():
            shutil.copy2(f, schema_dst / f.name)

    _copy_scripts(ist / "scripts", pkg)

    seed = pkg / "seed" / "custom"
    if not custom.exists():
        shutil.copytree(seed, custom)
        print(f"seeded custom overlay → {custom}")
    else:
        # migrate: ensure expected files exist; never overwrite sources.toml if present
        for rel in ("sources.toml", "policy.toml"):
            target = custom / rel
            if not target.is_file() and (seed / rel).is_file():
                shutil.copy2(seed / rel, target)
                print(f"migrated missing {rel}")
        for sub in ("templates", "rubrics"):
            (custom / sub).mkdir(parents=True, exist_ok=True)
            seed_sub = seed / sub
            if seed_sub.is_dir():
                for f in seed_sub.glob("*"):
                    dest = custom / sub / f.name
                    if f.is_file() and not dest.exists():
                        shutil.copy2(f, dest)
        print(f"preserved existing custom overlay → {custom}")

    (repo / ".research").mkdir(parents=True, exist_ok=True)
    print(f"OK: setup at {repo}")
    print("  layer1: _research/ (rebuildable)")
    print("  layer2: _research/custom/ (survives upgrade)")
    print("  layer3: .research/ (never wiped)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
