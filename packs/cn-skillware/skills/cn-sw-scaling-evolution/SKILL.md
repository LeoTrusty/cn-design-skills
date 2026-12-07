---
name: cn-sw-scaling-evolution
description: >
  This skill should be used when projecting skillware growth: when to stay a
  single skill, when to add modules/catalogs, when to become a platform with
  setup/overlay — 10× skills/teams/hosts. Climb only on falsifiable signals.
  Use whenever this concern is active, even if they do not name
  `cn-sw-scaling-evolution`.
---

# Skillware scaling evolution

Grow **one bottleneck at a time** — do not day-1 platform a three-file skill.
Scoping picks the **starting** class; this method decides **when to climb**.

## When to reach for this

- "Should we be like BMAD/ECC now?"
- Skill count, team count, or host count exploding.
- Install/update pain, routing collisions, overlay requests, hand-synced hosts.

## When NOT to

- Greenfield MVP still fits single skill + scripts — stay (`cn-sw-requirements-scoping`).
- Designing the checker/overlay/catalog **mechanics** — own blocks below; here only
  the **climb trigger**.

## Clarify first

- **Current rung?** (see ladder)
- **Which signal fired?** Must be falsifiable (incident, not vibe).
- **What must NOT climb yet?** Name the next rung's cost (setup UX, catalog authoring).

## Method — ladder

1. **Single skill + scripts** — breaks when stages/roles collide in one file.  
2. **Pipeline + artifact DAG + checker** — breaks when many products share core tools.  
3. **Catalog + install groups** — breaks when teams need safe overrides without forks.  
4. **Setup + install-state + custom overlay** — breaks when multi-host/matrix ops dominate.  
5. **Platform (modules, profiles, provenance, inert module records)** — productize governance.

Climb **one** rung per signal cluster. Do not skip to 5 because a blog used the word platform.

## Falsifiable triggers

| Signal | Climb toward | Owning mechanics |
|--------|--------------|------------------|
| Repeated wrong-skill fires | catalog + Tier2 | `cn-sw-routing-catalog` · verification |
| Context overflow / entry bloat | progressive split | `cn-sw-progressive-load` |
| Forks to change one flag | overlay | `cn-sw-config-overlay` |
| Update wipes user edits | install-state / overlay split | config · packaging |
| 3+ hosts hand-synced | generated adapters | `cn-sw-host-adapter` |
| Module roster + setup UX | platform / profiles | packaging · routing inert records |

## Required design output

1. Current rung + evidence.  
2. Next rung **or** explicit "stay" with watch signals.  
3. Decision row: what climbing solves / worsens / undo condition.  
4. Named non-goals (e.g. no day-1 marketplace).

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Stakeholder demands "full platform" day-1 | Show ladder; offer pipeline MVP; OOS platform |
| Climb without signal | Reject; log as vanity complexity |
| Skip rungs (skill → platform) | Force intermediate catalog/overlay pain to appear first |
| Climb creates dual routers / wiped custom | Pair routing dual-router rule + packaging setup-after-update |

## Trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Stay on current rung | Delivery speed | May re-hit known pain | Signal table row trips |
| Climb one rung | Removes named bottleneck | Authoring/setup cost | Signal gone for N releases — consider stay/hold |
| Jump to platform | Marketing parity | Ops surface explosion | Never without ≥2 concurrent signals from table |

## How to apply

1. Locate rung from shipped surfaces (not aspirations).  
2. Match incidents to trigger table.  
3. Climb one; wire owning blocks.  
4. Write Decision + watch signals for the **next** climb.  
5. Reject day-1 platform without evidence.

## Related

- `cn-sw-requirements-scoping` · `cn-sw-routing-catalog` · `cn-sw-config-overlay`
- `cn-sw-packaging-release` · `cn-sw-host-adapter` · `cn-sw-progressive-load`

## References

- `references/deep-dive.md`
