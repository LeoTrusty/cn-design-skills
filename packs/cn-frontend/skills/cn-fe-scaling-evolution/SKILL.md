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
- **Falsifiable signal?** e.g. "two releases blocked last month waiting on another team"
  — without a real conflict count, stop.
- **Team topology?** 1 squad vs many product teams.
- **Release independence need?** Must team A ship without B?
- **Composition locus?** Whole page / zone vs in-page fragment vs runtime module.
- **Runtime isolation need?** Separate fail domains / tech stacks / legacy migrate?

## Method: client bottleneck ladder

Apply the **next** rung only:

1. **Single app, clear folders** — features as directories; shared DS package. *Breaks when* ownership conflicts and tangled imports dominate.
2. **Modular boundaries + lint/import rules** — enforce feature islands (`cn-fe-view-composition`). *Breaks when* deploy/release still couples everyone.
3. **Build split & route-based code split** — independent chunks; perf budgets. *Breaks when* teams need separate release trains or stacks.
4. **Package extraction** — internal libraries (DS, auth client) versioned. *Breaks when* package thrash or still one deploy artifact blocking teams.
5. **Separate deployables** — only with real team×release isolation need. Pick composition locus below. *Breaks when* UX consistency, perf, and shared data become the new ceiling.
6. **Platform concerns** — shared session, routing contract, observability, design system governance, remote failure/fallback. Treat as productized platform, not afterthought.
7. **Runtime scale path** — edge/CDN, caching, BFF, SSR/ISR — driven by traffic budgets (`cn-fe-ux-budget`, `cn-fe-data-fetching`), not by org chart alone.

### Cache ownership ladder (HTTP ≠ CDN ≠ app ≠ SW)

Name **who owns invalidation** before adding another cache:

| Layer | Typical use | Owner / invalidate by |
|-------|-------------|------------------------|
| **Fingerprinted static assets** | hashed JS/CSS/images | Build URL change; `Cache-Control: max-age=31536000, immutable` |
| **CDN / edge HTML or public GET** | shared, non-personalized | `s-maxage` / purge; **never** Set-Cookie personal pages as public |
| **App server-state cache** | Query/SWR freshness | keys + mutation invalidate (`cn-fe-server-state`) |
| **Service Worker / Cache Storage** | optional offline shell | versioned SW; explicit scope (`cn-fe-error-ux`) |

Mixing layers without owners causes "stale forever" or double-fetch storms.

Vertical "scale up" on the client often means **simplify**: fewer globals, fewer
providers, stricter budgets — before distributed UI.

### Composition locus (when step 5 is justified)

Climb only as far as the constraint requires (org solution ≠ user-perf solution):

| Locus | Techniques | Use when | Cost |
|-------|------------|----------|------|
| **Build-time** | monorepo packages | Types + one optimized bundle > independent deploy | Coupled release |
| **Routing zones** | path proxy / multi-zones | Team owns a whole app behind a path; no shared runtime | Hard nav across zones; duplicated shell; SEO/sitemap/canonical coherence |
| **Server/edge compose** | SSI/ESI / fragment HTML | SEO + first paint; fragment-level assemble | Infra; hydrate interactivity |
| **Runtime client** | Module Federation, import maps, web components, iframes | True independent deploy + in-page composition / stack freedom | Runtime tax, dep governance, remote failure UX |

**Defaults:** monorepo → zones before runtime MF. MF is a *mechanism*, not the
definition of microfrontends. Prefer vertical **business** slices (orders,
inventory) over horizontal layers (buttons, forms).

### When NOT to take step 5

| Real need | Cheaper answer |
|-----------|----------------|
| Reuse Button / DS | Internal package — not remotes |
| LCP / weak-net perf | Budgets + split + CDN — runtime compose usually *hurts* |
| 1–3 engineers, no release queue | Stay modular monolith |
| Early product, boundaries thrash | Wait until domains stabilize |
| Hard sandbox untrusted UI | iframe (accept UX cost) |

## Pitfalls / where it misleads

- **Microfrontends as fashion** — pay integration tax early.
- **Confusing user traffic with team scale** — different levers.
- **Shared global store as integration bus** — couples forever; remotes lose independence.
- **Ignoring UX continuity** — each team a different spinner language.
- **Skipping step 2** — federation without module discipline = distributed mess.
- **Remote without fallback** — treat remote load failure as a first-class degrade path (`cn-fe-error-ux`).
- **Zone SEO traps** — preview/noindex hosts, conflicting canonicals, split sitemaps.
  *Mitigate:* production custom domain; coherent sitemap index; one trailing-slash/404 owner.
- **Cross-zone hard nav tax** — journeys that hop zones every click feel slow.
  *Mitigate:* colocate co-browsed paths in one zone before adding remotes.

## Dos and don'ts
- **Cross-zone hard nav tax** — journeys that hop zones every click feel slow.
  *Mitigate:* colocate co-browsed paths in one zone before adding remotes.
- **Cache layer confusion** — long `immutable` on non-fingerprinted URLs, or CDN-caching personalized HTML.
  *Mitigate:* fingerprint assets; `no-store` for private; public CDN only without Set-Cookie.
- **BFF as domain brain** — pricing/eligibility duplicated per client.
  *Mitigate:* BFF aggregates/shapes; domain services own rules (`cn-fe-data-fetching`).

## Dos and don'ts

**Do:** Name the current ceiling with a falsifiable signal; take one rung; keep a shared DS + auth story; version remote entry URLs for rollback.  
**Don't:** Draw the end-state platform on day one; don't equate "monorepo" with "modular"; don't use MF to fix LCP.

## Related building blocks

- `cn-fe-view-composition` — *implements* early boundaries
- `cn-fe-ux-budget` / `cn-fe-rendering-perf` — *drive* runtime scale
- `cn-fe-data-fetching` — *owns* BFF aggregation choreography
- `cn-fe-error-ux` — *owns* remote/zone / offline failure UX
- `cn-fe-observability` — *proves* scale changes in the field
- `cn-fe-architecture-diagram` — *draws* the chosen rung only

## References

- Sibling spirit: system-design `scaling-evolution` (server ladder ≠ client ladder)
- GitHub enterprise-UI / MF FAQ material (composition locus) — validate against org pain signals
- 掘金/知乎微前端选型文 — raw for interview drills; forces above are generic
