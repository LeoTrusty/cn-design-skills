---
name: cn-sw-config-overlay
description: >
  This skill should be used when designing skillware project configuration layers:
  install-state dirs, custom overlays, merge order, upgrade survival, setup writers,
  customize keys as compatibility promises — not work-product output folders. Use
  whenever this concern is active, even if they do not name `cn-sw-config-overlay`.
---

# Config overlay

Own **how users/teams change behavior without forking the shipped tree**, and
**what setup writes as project install-state**. Every exposed key is a
**compatibility promise**.

## When to reach for this

- Second team would otherwise fork to change a path/template/flag.
- Install-time setup must write project runtime (`_runtime/`-style) + scripts.
- Upgrade must preserve team/user overrides.
- Choosing env/profiles vs customize.toml vs CLI flags.

## When NOT to

- Work products / initiative output → `cn-sw-artifact-truth`.
- Host path projection only → `cn-sw-host-adapter`.
- Catalog membership lists → `cn-sw-routing-catalog` (user’s **enabled** group is config).
- Changing the skill’s core identity (rename product purpose) → new skill/module, not overlay.

## Clarify first — 三分（强制）

| Layer | Examples | Upgrade |
|-------|----------|---------|
| **0 Shipped** | skill tree, default `customize.toml`, default DAG | Overwritten by update |
| **1 Install-state** | `_runtime/config.toml`, `_runtime/scripts/`, module records | Rebuildable; **migrate** user answers |
| **2 Overlay** | `_runtime/custom/<skill>.toml`, `.user.toml`, `~/.product/`, project DAG override | **Must survive** |
| **3 Artifacts** | `_output/`, `.pipe/<feature>/` | Owned by artifact-truth; **never wipe** on update |

Never teach “everything under `_bmad/**`” as one blob — split 1/2 vs 3 by name.

## The options

| Option | Use when |
|--------|----------|
| **customize.toml + resolve script** | Deep per-skill knobs; team/user files under custom/ |
| **Env + profiles** | Install matrices / feature packs at setup |
| **Flags / CLI** | Ephemeral per-run options (lang, stop-after) |
| **Ship-immutable only** | Solo portable skill; document fork-as-Pivot honestly |

### What earns a setting (all three yes)

1. Genuinely varies across users/teams.  
2. Is an **input the skill consumes** (path, template, standing fact) — not “what the skill is”.  
3. Hiding it would force a fork (a one-line persistent fact may be enough — then skip a dedicated key).

Prefer concrete values over boolean feature toggles (toggles often mean deferred design).

### Resolve rules (defaults)

- Skill reads resolved values via **one resolve script** — does **not** hand-parse/merge TOML, does **not** write its own override files.
- Declare-in-customize but hardcode-in-SKILL = **dead key defect**.
- Defaults must run with **zero** overrides.
- Merge sketch: scalars replace; arrays append; arrays-of-tables merge by `code`/`id` when present.
- Order: shipped ← team custom ← user custom.

## Required design output

1. Paths for layers 1–2 (and explicit “artifacts = layer 3 elsewhere”).
2. Merge order + resolve command/skill name.
3. Survive table (rename/migrate on setup).
4. **Forbidden overrides** (security/checker policy/exit-code gates).
5. Who writes layer 1 (setup command/skill).
6. Key list with “when to override” comments — or explicit “no overlay in v1”.

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Update clobbers team paths | Overlays outside skill tree; setup migrate |
| Dead keys (override ignored) | Review: every key referenced after resolve |
| Overlay disables checker | Forbidden allowlist; Tier1 test |
| Users edit `_output/` as “config” | Docs + kind labels; keep roots separate |
| Boolean toggle explosion | Replace with concrete consumed values |
| Fork culture returns | Re-check “earns a setting” before new keys |

## How to apply

1. Draw 三分 paths on the target repo.  
2. List candidate knobs → filter with “earns a setting”.  
3. Choose resolve mechanism; ban hand-merge in skills.  
4. Write forbidden override list (gates/security).  
5. Define setup’s write/migrate duties for layer 1–2.  
6. Pair packaging (`cn-sw-packaging-release`) so update runs setup.  
7. Decision table + Stress.

## Dos and don'ts

**Do**
- Treat keys as API; keep stable.
- Store overlays where `skills update` cannot overwrite them.
- Run clean on zero overrides.

**Don't**
- Don't merge install-state and artifact output into one mental folder.
- Don't let skills write `_custom/` themselves (except rare documented first-run).
- Don't expose identity fields (product name/role) as “customize” — ship a new module.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Teams installing | ≥2 → overlay almost mandatory |
| Override keys | Each key = forever compat cost |
| Setup migrate failures | Drives rename policy / retired.toml |
| Forks observed | Signal missing overlay |

## Choosing a provider

`references/providers/generic.md` first; host-specific “where `.claude` sits vs `_runtime`” in host providers.

## Related building blocks

- `cn-sw-artifact-truth` — *owns* layer 3
- `cn-sw-packaging-release` — *runs* setup after update
- `cn-sw-host-adapter` — *projects* paths, doesn’t own merge semantics
- `cn-sw-determinism-boundary` — *forbids* overlay weakening gates

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
- `references/providers/claude-code.md`
- `references/providers/cursor.md`
