# Distill — cn-frontend round (52 + SEO + Next proxy + state)

**Protocol:** `meta/skill-distill`. allow-new-block: **no**. Web search: yes (Next docs Proxy/Auth/Multi-zones; TanStack SSR; SEO heuristics).

## Sources

Local: `面试题/52-…顾问分析`, `21-Next.js-SEO`, `02-seo面试题`, `20-Next.js题库`, `04/05/22` TanStack/hydrate (decision subset).  
Web: nextjs.org Proxy/Authentication/Multi-zones/Redirecting; TanStack Query SSR guide.

## Validate ACCEPT → landed

| Claim | Landing | Strength | Authority note |
|-------|---------|----------|----------------|
| Behavior vs visual tracks; no design → skip visual | requirements-scoping | default | 52 + delivery practice |
| Code/route map = active truth; docs index codeRefs | requirements-scoping | default | 52 |
| Audit ≠ implement; design intake adapter | requirements + view-composition | default | 52 |
| Slice = vertical shippable | view-composition | heuristic | 52 |
| Pixel-only done trap | view-composition | heuristic | 52 |
| Indexable public shell; soft-404 | routing | default | SEO wiki + crawl HTML fact |
| Rewrite≠auth redirect; open-redirect safe from | routing | **default** | Next auth/redirect docs |
| Locale force-redirect hurts crawl | routing | default | SEO practice (+ web SEO writeups) |
| Canonical in page metadata not edge-only | routing | default | SEO + web |
| Edge optimistic + DAL authz | routing + react provider | **default** | Next Authentication guide |
| Proxy cheap; matcher excludes static | providers/react.md | platform | Next Proxy docs (Middleware→Proxy rename) |
| Multi-zones hard nav / assetPrefix / sitemap coherence | scaling-evolution | default | Next Multi-zones docs |
| SSR dehydrate/hydrate; no cross-user QC | server-state (+ react provider) | default | TanStack SSR docs |
| Three-tier URL/client/server | client-state | default | reinforced by web + existing pack |
| CSR-only public PDP hurts SEO/LCP | rendering-perf | default | SEO wiki |

## REJECT

- Figma Frame naming / Code Connect / pixel QR encyclopedias
- Google Search Console操作流水、整站 SEO checklist 背诵
- Next `proxy.ts` API trivia as generic defaults
- New `cn-fe-seo` block (options still fit routing/server-state/perf)

## Triggers

+10 near-miss cases in `meta/evals/trigger-evals.json`.
