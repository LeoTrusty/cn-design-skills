---
name: cn-fe-architecture-diagram
description: >
  This skill should be used when the user asks about draw frontend architecture,
  diagram UI layers, visualize React app structure, or render a structural
  diagram of the frontend design. Render a self-contained structural diagram of
  the frontend design. Use it whenever this concern is active, even if they do
  not name `cn-fe-architecture-diagram`.
---

# Frontend architecture diagram

Render a **self-contained structural diagram** of the current frontend design:
routes/layouts, feature islands, client vs server state, fetch edges, and
degradation boundaries. The diagram is a communication tool — not the design
process itself.

## When to reach for this

When the composition has stabilized enough to show; when stakeholders need a
shared picture; when documenting `docs/design/`. Re-draw after pivots.

## When NOT to

Don't diagram before clarify/quantify (pretty wrong boxes). Don't replace
trade-off tables with a wallpaper of logos.

## Clarify first

- **Audience?** Implementers vs PMs — density differs.
- **Decision to highlight?** State ownership? Route tree? Deploy boundaries?
- **Scope?** One journey vs whole app.
- **Omit?** Libraries as logos unless the choice is the point.

## Method steps

1. **Pick one primary view** — route/layout tree, OR state ownership, OR deploy
   modules. Rarely all three in one tangle.
2. **Boxes = ownership** — layout shell, feature islands, server cache, APIs,
   design system. Label with responsibility verbs.
3. **Edges = runtime facts** — navigates, fetches, invalidates, streams — not
   every import.
4. **Mark budgets & failure** — note LCP path, error boundaries, degraded panels.
5. **Annotate decisions** — short "why" on contested edges (solves/worsens).
6. **Render** — Mermaid/ASCII in-doc; keep legends; avoid proprietary icon soup.
7. **Sync with design doc** — diagram follows the written decisions, not vice versa.

### Suggested Mermaid skeletons

**Route/layout**

```mermaid
flowchart TB
  Shell[App Shell] --> List[List Route]
  Shell --> Detail[Detail Route]
  Detail --> Panel[Feature Island]
```

**State ownership**

```mermaid
flowchart LR
  UI[Client UI state] -.-> Cache[Server state cache]
  Cache --> API[Remote API]
```

## Pitfalls / where it misleads

- **Logo architecture** — Next + Query + Zustand stickers without forces.
- **Missing failure** — only happy arrows.
- **Over-detail** — every component file as a box.
- **Stale diagram** — not updated after pivot.
- **Implying sequencing** where only structure exists.

## Dos and don'ts

**Do:** One concern per diagram; match boxes to skills used; show degrade paths.  
**Don't:** Treat the diagram as proof the design is correct.

## Related building blocks

- All `cn-fe-*` components — *supply* boxes/edges
- `cn-frontend-design` — *calls* this when the design settles

## References

- Trade-off table still required beside the picture (`meta/TRADEOFF-FRAMEWORK.md`)
