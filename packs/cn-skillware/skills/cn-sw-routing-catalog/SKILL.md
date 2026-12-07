---
name: cn-sw-routing-catalog
description: >
  This skill should be used when designing how skillware is discovered and routed:
  description triggers, explicit catalogs with ±triggers, meta-skill flowcharts,
  install groups, companion load order, and collision avoidance. Use whenever this
  concern is active, even if they do not name `cn-sw-routing-catalog`.
---

# Routing and catalog

Own **how the right skill fires** and **how install groups are declared** — single
source of truth; no hand-edited drift copies. Description text is a **routing API**,
not a place to dump procedure.

## When to reach for this

- Many skills; near-miss triggers; wrong-skill cost is non-toy.
- Install groups / modules (catalog, bmod-style packages).
- Meta-skill "which skill next" maps vs native host routers.
- Companion / required-depth / handoff ordering between skills.

## When NOT to

- User preference overlays ("enable module X") → catalog lists options; overlay
  stores choice (`cn-sw-config-overlay`).
- Stage order / verified handoff → `cn-sw-orchestration`.
- What enters context after a skill is selected → `cn-sw-progressive-load`.
- Tier1 structure / Tier3 behavioral harness details → `cn-sw-verification-stack`
  (this block owns **what near-misses to declare** and description-as-API).

## Clarify first

- **Discovery mechanism?** Host description embedding vs explicit catalog vs both.
- **Collision cost?** Wrong skill on money / path / release-critical flows.
- **Install granularity?** Whole pack vs groups vs single skill.
- **Native router already on?** If yes → do **not** also always-on a meta router.
- **Route-only vs execute?** Asking "which skill?" must not silently do the domain work.

## The options

| Option | Use when |
|--------|----------|
| **Description triggers only** | Small set; carefully written descriptions; still run Tier2 |
| **Explicit catalog YAML** | ±triggers, companions, install_groups; derived maps generated |
| **Meta-skill flowchart** | No native router **and** no catalog yet — human-readable index only |
| **Lexical/routing eval (Tier2)** | CI catches collisions; fail → **fix description**, not only the eval |

### Description = routing API (required)

Write the frontmatter `description` as a **third-person trigger**:

- Include **Use when…** and **negative / sibling conflict** cues.
- **Do not** put procedure steps in description (models follow the summary, not the body).
- Treat vocabulary as a **compatibility surface** — rename words ⇒ re-run Tier2.

### Catalog SoT

- One authoritative catalog path (YAML/JSON/TOML).
- Fields typically: `technical_id` (stable install/report id) ≠ display name;
  `±triggers`; `install_groups`; companion declarations.
- Derived routing-maps / indexes are **generated or synced** — never hand-edited twins.

### Companion types (execution order)

| Type | Behavior |
|------|----------|
| **required** | Load before/alongside owner; missing → report gap, do not pretend loaded |
| **recommended** | Enter only when stated condition holds |
| **handoff** | Serial after owner; pass declared payload |
| **optional-depth** | Only when user asks for depth |

### Route-only vs route-and-continue

Split skills or contracts:

- **Route-only** — answer "which skill / group" and **stop**.
- **Route-and-continue** — explicit continue into owner execution.

Never let a router skill quietly author domain deliverables.

### Dual-router rule

At most **one** active discovery brain:

- Host has a native skill router → keep meta-skill **out** of always-on preload.
- No native router → catalog and/or one meta index is OK.

### Inert module records

Platform modules may ship **metadata-only** records whose description says
"never invoke" — real entry skills absorb intent. Do not make inert records
triggerable.

## Required design output

1. Catalog **SoT path** (or explicit "description-only until N skills").
2. Near-miss pairs for Tier2 (`cn-sw-verification-stack`).
3. Install groups list (`technical_id`s).
4. Companion graph (if any) + missing-companion behavior.
5. Decision: route-only vs continue; dual-router stance per host.

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Silent mis-route | Tier2 positive top-k + negative "must not steal"; harden description |
| Catalog drift from hand-edited map | Delete twin; regenerate from SoT |
| Meta + native both always-on | Disable one; document host provider |
| Missing companion pretended OK | Fail closed; list gap in artifact |
| Router does domain work | Split route-only skill; Stress in Decision table |

## Trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Catalog SoT | Drift control | Authoring overhead | ≤5 skills, zero costly collisions for N months |
| Description-only | Fast | Silent mis-route | First costly mis-fire → catalog + Tier2 |
| Meta flowchart | Human navigation | Second router risk | Native router arrives → demote meta |

## How to apply

1. Count skills + name collision cost.  
2. Pick discovery option; enforce dual-router rule.  
3. Write descriptions as routing API; declare near-misses.  
4. If catalog: SoT + generate maps; define groups + companions.  
5. Wire Tier2 in verification; Decision + Stress.

## Dos and don'ts

**Do**
- Keep `technical_id` stable across renames of display strings.
- Fix description first when Tier2 fails.
- Mark install_groups as **install** granularity, not a routing substitute.

**Don't**
- Don't hand-edit derived routing maps.
- Don't put workflows in description.
- Don't always-on two routers.

## Related

- `cn-sw-verification-stack` · `cn-sw-progressive-load` · `cn-sw-packaging-release`
- `cn-sw-scaling-evolution` · `cn-sw-config-overlay`

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
