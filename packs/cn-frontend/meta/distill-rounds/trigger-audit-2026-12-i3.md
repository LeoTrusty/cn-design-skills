# Trigger near-miss audit (frontend, iteration-3 prep)

Manual pass over OWNERSHIP.pack.md vs trigger-evals.json.

## Corrections

| Query | Was | Now | Reason |
|-------|-----|-----|--------|
| public PDP SEO — first HTML title/body | routing | **server-state** | Claim is SSR/indexable **payload**; routing owns path IA separately |
| proxy.ts cookie vs Server Action | routing (kept) | routing | Bounce/matcher is routing; wording clarified vs scaling |

## Added near-misses

- SSR shell vs indexable path segments → routing (vs server-state)
- LCP budget vs virtualization order → ux-budget (vs rendering-perf)
- rewrite to zone origin + assetPrefix → scaling (vs routing vanity rewrite)

## Confirmed OK

- dual-track / audit → requirements-scoping
- design intake adapter → view-composition
- rewrite vs redirect login/vanity → routing
- locale force-redirect → routing
- multi-zones hard nav → scaling
- dehydrate/HydrationBoundary → server-state
- three-tier URL/Zustand/Query → client-state
