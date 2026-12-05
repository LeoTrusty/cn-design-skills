---
name: cn-fe-scaling-evolution
description: >
  This skill should be used when the user asks about frontend scaling, module
  boundaries, microfrontends when, 10× features/teams/traffic on the client, or
  what breaks first as the UI grows. Project what changes at 10× features/teams/
  traffic on the client. Use it whenever this concern is active, even if they do
  not name `cn-fe-scaling-evolution`.
---

# Frontend scaling evolution

Grow the **client architecture one bottleneck at a time**: features, teams,
bundle weight, and traffic — not a memorized end-state diagram. Day-one
microfrontends for a 3-screen MVP is the same sin as day-one sharding.

## When to reach for this

"What if we 10× features/teams?", "when microfrontends?", module boundaries,
bundle or deploy contention, multi-team ownership fights.

## When NOT to

Do not pre-build platform complexity the numbers don't demand (YAGNI). If a
modular monolith (clear folders + CI) still fits, stop.

## Clarify first

- **What scales?** Features? Engineers? Users/traffic? All differ.
- **Current pain?** Merge conflicts, bundle size, deploy coupling, runtime perf?
- **Team topology?** 1 squad vs many product teams.
- **Release independence need?** Must team A ship without B?
- **Runtime isolation need?** Separate fail domains / tech stacks?

## Method: client bottleneck ladder

Apply the **next** rung only:

1. **Single app, clear folders** — features as directories; shared DS package. *Breaks when* ownership conflicts and tangled imports dominate.
2. **Modular boundaries + lint/import rules** — enforce feature islands (`cn-fe-view-composition`). *Breaks when* deploy/release still couples everyone.
3. **Build split & route-based code split** — independent chunks; perf budgets. *Breaks when* teams need separate release trains or stacks.
4. **Package extraction** — internal libraries (DS, auth client) versioned. *Breaks when* package thrash or still one deploy artifact blocking teams.
5. **Separate deployables (microfrontends / modules federation / iframes)** — only with real team×release isolation need. *Breaks when* UX consistency, perf, and shared data become the new ceiling.
6. **Platform concerns** — shared session, routing contract, observability, design system governance. Treat as productized platform, not afterthought.
7. **Runtime scale path** — edge/CDN, caching, BFF, SSR/ISR — driven by traffic budgets (`cn-fe-ux-budget`, `cn-fe-data-fetching`), not by org chart alone.

Vertical "scale up" on the client often means **simplify**: fewer globals, fewer
providers, stricter budgets — before distributed UI.

## Pitfalls / where it misleads

- **Microfrontends as fashion** — pay integration tax early.
- **Confusing user traffic with team scale** — different levers.
- **Shared global store as integration bus** — couples forever.
- **Ignoring UX continuity** — each team a different spinner language.
- **Skipping step 2** — federation without module discipline = distributed mess.

## Dos and don'ts

**Do:** Name the current ceiling; take one rung; keep a shared DS + auth story.  
**Don't:** Draw the end-state platform on day one; don't equate "monorepo" with "modular".

## Related building blocks

- `cn-fe-view-composition` — *implements* early boundaries
- `cn-fe-ux-budget` / `cn-fe-rendering-perf` — *drive* runtime scale
- `cn-fe-architecture-diagram` — *draws* the chosen rung only

## References

- Sibling spirit: system-design `scaling-evolution` (server ladder ≠ client ladder)
