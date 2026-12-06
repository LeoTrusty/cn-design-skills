---
name: cn-mobile-architecture-diagram
description: >
  This skill should be used when the user asks about draw mobile architecture
  diagram, visualize app layers, or render a structural diagram of the mobile
  design. Render a self-contained structural diagram of the mobile architecture.
  Use it whenever this concern is active, even if they do not name
  `cn-mobile-architecture-diagram`.
---

# Mobile architecture diagram

Render a **self-contained structural diagram** of the current mobile design:
navigation shells, feature islands, client vs remote state, networking/offline
edges, and degradation boundaries. The diagram is a communication tool — not the
design process itself.

## When to reach for this

When the composition has stabilized enough to show; when stakeholders need a
shared picture; when documenting `docs/design/`. Re-draw after pivots.

## When NOT to

Don't diagram before clarify/quantify (pretty wrong boxes). Don't replace
trade-off tables with a wallpaper of logos (RN/Flutter/Firebase stickers).

## Clarify first

- **Audience?** Implementers vs PMs — density differs.
- **Decision to highlight?** State ownership? Nav graph? Module/share boundary?
- **Scope?** One journey vs whole app.
- **Omit?** Libraries as logos unless the choice is the point.

## Method steps

1. **Pick one primary view** — nav/shell tree, OR state ownership, OR module/share boundary. Rarely all three in one tangle.
2. **Boxes = ownership** — shell, feature islands, remote cache, outbox, APIs, design system. Label with responsibility verbs.
3. **Edges = runtime facts** — navigates, fetches, invalidates, enqueues, resumes — not every import.
4. **Mark budgets & failure** — cold-start path, error boundaries, offline/pending, permission deny.
5. **Annotate decisions** — short "why" on contested edges (solves/worsens).
6. **Render** — Mermaid/ASCII in-doc; keep legends; avoid proprietary icon soup.
7. **Sync with design doc** — diagram follows written decisions, not vice versa.

### Suggested Mermaid skeletons

**Nav / shell**

```mermaid
flowchart TB
  Tabs[Tab Shell] --> Home[Home Stack]
  Tabs --> Profile[Profile Stack]
  Home --> Detail[Entity Detail]
```

**State ownership**

```mermaid
flowchart LR
  UI[Client UI state] -.-> Cache[Remote state cache]
  Cache --> API[Remote API]
  Outbox[Durable outbox] --> API
```

## Pitfalls / where it misleads

- **Logo architecture** — Flutter + Bloc + Firebase stickers without forces.
- **Missing failure** — only happy arrows; no offline/pending/deny.
- **Over-detail** — every widget file as a box.
- **Stale diagram** — not updated after pivot.
- **Implying sequencing** where only structure exists.

## Dos and don'ts

**Do:** One concern per diagram; match boxes to skills used; show degrade/offline paths.  
**Don't:** Treat the diagram as proof the design is correct.

## Related building blocks

- All `cn-mobile-*` components — *supply* boxes/edges
- `cn-mobile-design` — *calls* this when the design settles

## References

- Trade-off table still required beside the picture (`meta/TRADEOFF-FRAMEWORK.md`)
