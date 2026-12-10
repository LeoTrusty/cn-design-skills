---
name: cn-sw-config-overlay
description: >
  This skill should be used when designing skillware project configuration layers:
  install-state dirs, custom overlays, merge order, upgrade survival, setup writers,
  customize keys as compatibility promises, WHAT capability classes (context / talk /
  pointers / action tables), lifecycle seams (not host Stop hooks), dual-mode values —
  not work-product output folders. Use whenever this concern is active, even if they
  do not name `cn-sw-config-overlay`.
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
- Deciding which **WHAT** capabilities (A–D) and **lifecycle seams** a product exposes.

## When NOT to

- Work products / initiative output → `cn-sw-artifact-truth`.
- Host path projection only → `cn-sw-host-adapter`.
- Catalog membership lists → `cn-sw-routing-catalog` (user’s **enabled** group is config).
- Changing the skill’s core identity (rename product purpose) → new skill/module, not overlay.
- Host Stop/Write **runtime hooks** (mechanical gates) → `cn-sw-runtime-surface` +
  `cn-sw-determinism-boundary` — not the same as config **lifecycle seams**.
- Stage DAG / stage-stop semantics → `cn-sw-orchestration` (seams may *align* with
  stage boundaries; overlay does not own the DAG).

## Clarify first — 三分（强制）

| Layer | Examples | Upgrade |
|-------|----------|---------|
| **0 Shipped** | skill tree, default `customize.toml`, default DAG | Overwritten by update |
| **1 Install-state** | `_runtime/config.toml`, `_runtime/scripts/`, module records | Rebuildable; **migrate** user answers |
| **2 Overlay** | `_runtime/custom/<skill>.toml`, `.user.toml`, `~/.product/`, project DAG override | **Must survive** |
| **3 Artifacts** | `_output/`, `.pipe/<feature>/` | Owned by artifact-truth; **never wipe** on update |

Never teach “everything under `_bmad/**`” as one blob — split 1/2 vs 3 by name.

## Capabilities — two axes

Overlay changes sit on **mechanism primitives** (see `references/deep-dive.md`):
override, list merge, dual-mode values, path anchors, single resolve, upgrade
survive, forbidden. Designers declare **what** and **when**:

### WHAT（改哪类行为）

| | Capability | Team feels | Built from |
|--|------------|------------|------------|
| **A** | Inject context | Standing facts / rules without fork | Dual-mode values + list merge |
| **B** | Change execution talk | Extra or replacement instructions a step consumes | Scalar / string override |
| **C** | Retarget resources | Templates, policy tables, output roots | Path anchors + override / dir overlay |
| **D** | Edit action tables | Add/replace menu rows, lenses, technique rows by `code`/`id` | Array-of-tables merge |

Not every product needs all four. v1 often ships **A′** (domain policy files) + **C**
(templates/rubrics) without D (menus/lenses) or prompt-in-toml personas.

### WHEN（何时生效）

| Placement | Meaning |
|-----------|---------|
| **Global override** | Replace a shipped scalar/recipe wholesale |
| **Lifecycle seam** | Named no-op slots (activation before/after, stage before/after, on_complete, …); default empty |
| **Table-row merge** | D’s own axis — match `code`/`id` replace, else append |

**Lifecycle seam ≠ fifth WHAT.** Payload on a seam is still A/B/C/D (usually B talk,
sometimes A facts or `skill:` invoke). Prefer seams for *additive* behavior; use
global override when the whole recipe must change.

**Naming cut:** *config lifecycle seam* (this skill) vs *host Stop/Write hook*
(runtime surface). Do not document them as one word “hooks” without the cut.

## The options

| Option | Use when |
|--------|----------|
| **customize.toml + resolve script** | Deep per-skill knobs; seams; dual-mode facts; team/user files under custom/ |
| **Domain overlay files** | Few stable policy/template trees (`sources.toml`, `templates/`) — same layer 2 |
| **Env + profiles** | Install matrices / feature packs at setup |
| **Flags / CLI** | Ephemeral per-run options (lang, stop-after); optional invoke-time overlay |
| **Ship-immutable only** | Solo portable skill; document fork-as-Pivot honestly |

### What earns a setting (all three yes)

1. Genuinely varies across users/teams.  
2. Is an **input the skill consumes** (path, template, standing fact, seam payload) — not “what the skill is”.  
3. Hiding it would force a fork (a one-line persistent fact may be enough — then skip a dedicated key).

Prefer concrete values over boolean feature toggles (toggles often mean deferred design).

### Dual-mode values (default shape for A + seam payloads)

| Prefix | Meaning |
|--------|---------|
| *(none)* | Literal fact or instruction |
| `file:` | Path or glob; load contents as the value |
| `skill:` / `tool:` | Optional — invoke installed skill or name an external tool + when |

Not every key is dual-mode (pure paths, enums, and long replaced recipes stay scalar).
Declare per key. Dead key if declared dual-mode but skill never branches on prefix.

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
4. **Forbidden overrides** (security/checker policy/exit-code gates; **including seam payloads**).
5. Who writes layer 1 (setup command/skill).
6. Key list with “when to override” comments — or explicit “no overlay in v1”.
7. **WHAT map:** which of A–D this product exposes (and which deferred).
8. **Seam table:** named lifecycle seams (or explicit “no seams in v1”); align names with orchestration stages when multi-stage.
9. **Value shape per key:** scalar | dual-mode | table-row — so reviewers catch dead keys.

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Update clobbers team paths | Overlays outside skill tree; setup migrate |
| Dead keys (override ignored) | Review: every key referenced after resolve |
| Overlay disables checker | Forbidden allowlist; Tier1 test |
| Seam skips gate / fakes stage done | Same Forbidden; seams never replace checker exit |
| Users edit `_output/` as “config” | Docs + kind labels; keep roots separate |
| Boolean toggle explosion | Replace with concrete consumed values |
| Fork culture returns | Re-check “earns a setting” before new keys |
| “Hooks” confuses Stop vs seam | Cut in design doc + host matrix footnote |

## How to apply

1. Draw 三分 paths on the target repo.  
2. Pick WHAT (A–D) + WHEN (global / seams / table rows) before naming keys.  
3. List candidate knobs → filter with “earns a setting”.  
4. Choose resolve mechanism; ban hand-merge in skills.  
5. Write forbidden override list (gates/security/seams).  
6. Define setup’s write/migrate duties for layer 1–2.  
7. Pair packaging (`cn-sw-packaging-release`) so update runs setup.  
8. Decision table + Stress.

## Dos and don'ts

**Do**
- Treat keys as API; keep stable.
- Store overlays where `skills update` cannot overwrite them.
- Run clean on zero overrides.
- Name seams explicitly; empty default = no-op.

**Don't**
- Don't merge install-state and artifact output into one mental folder.
- Don't let skills write `_custom/` themselves (except rare documented first-run).
- Don't expose identity fields (product name/role) as “customize” — ship a new module.
- Don't treat host Stop hooks as customize seams (or the reverse).
- Don't invent a fifth WHAT letter for “hooks” — use the WHEN axis.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Teams installing | ≥2 → overlay almost mandatory |
| Override keys | Each key = forever compat cost |
| Setup migrate failures | Drives rename policy / retired.toml |
| Forks observed | Signal missing overlay |
| Named seams | Each seam = compat + test surface; prefer few |

## Choosing a provider

`references/providers/generic.md` first; host-specific “where `.claude` sits vs `_runtime`” in host providers.

## Related building blocks

- `cn-sw-artifact-truth` — *owns* layer 3
- `cn-sw-packaging-release` — *runs* setup after update
- `cn-sw-host-adapter` — *projects* paths, doesn’t own merge semantics
- `cn-sw-determinism-boundary` — *forbids* overlay (and seams) weakening gates
- `cn-sw-runtime-surface` — *owns* host Stop/Write hooks (≠ lifecycle seams)
- `cn-sw-orchestration` — *owns* stage DAG; seam names should align when multi-stage

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
- `references/providers/claude-code.md`
- `references/providers/cursor.md`
