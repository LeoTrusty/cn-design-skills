---
name: cn-mobile-scaling-evolution
description: >
  This skill should be used when the user asks about mobile modularization,
  multi-module apps, multi-app portfolio, KMP share boundary, 10× features/teams
  on mobile, or what breaks first as the app grows. Project what changes with more
  platforms, modules, or team split. Use it whenever this concern is active, even
  if they do not name `cn-mobile-scaling-evolution`.
---

# Mobile scaling evolution

Grow the **client architecture one bottleneck at a time**: features, teams,
platforms, binary weight — not a memorized end-state diagram. Day-one KMP +
multi-repo for a 3-screen MVP is the same sin as day-one microfrontends.

## When to reach for this

"What if we 10× features/teams/platforms?", "when multi-module?", "KMP share
boundary?", module ownership fights, binary or release contention.

## When NOT to

Do not pre-build platform complexity the numbers don't demand (YAGNI). If a
modular monolith (clear folders + CI) still fits, stop.

## Clarify first

- **What scales?** Features? Engineers? Platforms? Users? All differ.
- **Current pain?** Merge conflicts, binary size, release coupling, rebuild times?
- **Falsifiable signal?** e.g. "two releases blocked waiting on another module".
- **Team topology?** 1 squad vs many product teams.
- **Release independence?** Must team A ship without B?
- **Share locus?** UI? domain logic? networking? none yet?

## Method: mobile bottleneck ladder

Apply the **next** rung only:

1. **Single app, clear folders** — features as directories; shared DS. *Breaks when* ownership conflicts and tangled imports dominate.
2. **Modular boundaries + lint/import rules** — feature islands (`screen-composition`). *Breaks when* build/release still couples everyone.
3. **Build modules / packages** — Gradle modules, Swift packages, Dart packages; binary & compile budgets. *Breaks when* teams need separate release trains or stacks.
4. **Shared domain kernel (optional KMP / shared lib)** — pure domain + models; UI stays per platform. *Breaks when* share boundary leaks UI/platform APIs.
5. **Multi-app portfolio** — shared packages across apps; explicit versioning. *Breaks when* UX/consistency and shared data become the new ceiling.
6. **Platform concerns** — shared session, navigation contracts, observability, DS governance, flag/rollout ownership — productized, not afterthought.
7. **Runtime scale path** — networking/offline/perf budgets (`ux-budget`, `networking`, `offline-sync`) driven by field numbers, not org chart alone.

### Share-boundary cheat sheet (KMP / shared lib)

| Share | Prefer | Avoid sharing |
|-------|--------|---------------|
| Domain rules / models | Yes | Widgets, navigation graphs |
| Networking DTOs + mappers | Often | Platform HTTP stacks as public API |
| Offline merge policy | Carefully | Disk schema without migration owner |
| UI | Rarely | "One UI to rule iOS+Android" without product force |

### When NOT to climb

| Real need | Cheaper answer |
|-----------|----------------|
| Reuse Button / DS | Internal package — not a new app |
| Cold start / binary | Budgets + defer + asset audit |
| 1–3 engineers, no release queue | Stay modular monolith |
| Early product, boundaries thrash | Wait until domains stabilize |
| "We might do iOS later" | Don't invent KMP on day one |

## Pitfalls / where it misleads

- **KMP as fashion** — pay integration tax early.
- **Confusing user growth with team scale** — different levers.
- **Shared global store as integration bus** — couples forever.
- **Skipping step 2** — multi-module without island discipline = distributed mess.
- **Sharing UI too early** — platform deltas explode the kernel.
- **组件化 buzz without change-rate cuts** — Router essays ≠ ownership; cut islands
  first (`cn-mobile-screen-composition`), then climb this ladder.
- **模块化 = 独立 App 幻想** — compile boundaries help builds; release independence
  needs step 5 evidence, not day-one.

## Dos and don'ts

**Do:** Climb one rung with a falsifiable pain signal; prefer vertical business modules.  
**Don't:** Draw the end-state org chart as day-one architecture.

## Related building blocks

- `cn-mobile-screen-composition` — *enforces* feature islands before modules
- `cn-mobile-ux-budget` / `runtime-perf` — *drive* binary & startup scale path
- `cn-mobile-design` — *orchestrates* when 10× appears
- `cn-mobile-architecture-diagram` — *draws* module/share boundaries

## References

- Sibling spirit: `cn-fe-scaling-evolution`
- Family loop: `meta/REASONING-LOOP.md`
