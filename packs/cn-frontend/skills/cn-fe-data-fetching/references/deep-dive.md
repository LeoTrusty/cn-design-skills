# Data fetching — deep dive

## Invalidation precision

Prefer: mutation response → `setQueryData` for known entities; invalidate list
keys that may include them; avoid `invalidateQueries()` with no filter.

## List-load ladder

| Pattern | Prefer when | Watch |
|---------|-------------|-------|
| Cursor / page links | Shareable position, SEO, admin tables | Page size vs INP |
| Load-more | Explicit control; simpler a11y | Extra click friction |
| Infinite / feed | Continuous skim engagement | CLS, footer shove, SEO; pair with reserved skeleton + optional virtualize |
| Prefetch next page | Sentinel approaches (`rootMargin`) | Wasted bandwidth if bounce rate high |

Infinite does **not** replace pagination of the **API**; it only changes when
the next page is requested. Growing DOM still needs `cn-fe-rendering-perf`.

## Interview drills

| Prompt | Design answer |
|--------|----------------|
| How avoid race on search? | Key by term; abort/ignore outdated; debounce input |
| Parallel vs waterfall? | Dependency graph; only sequence true edges |
| Optimistic update risks? | Rollback + disable conflicts; only when UX budget needs it |
| Infinite vs virtualize? | Infinite = fetch cadence; virtualize = DOM window — often both |

## EVAL-ONLY

Listing every TanStack option name without a critical-path graph.
