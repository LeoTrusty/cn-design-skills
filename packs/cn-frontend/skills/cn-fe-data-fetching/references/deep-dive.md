# Data fetching — deep dive

## Invalidation precision

Prefer: mutation response → `setQueryData` for known entities; invalidate list
keys that may include them; avoid `invalidateQueries()` with no filter.

## Interview drills

| Prompt | Design answer |
|--------|----------------|
| How avoid race on search? | Key by term; abort/ignore outdated; debounce input |
| Parallel vs waterfall? | Dependency graph; only sequence true edges |
| Optimistic update risks? | Rollback + disable conflicts; only when UX budget needs it |

## EVAL-ONLY

Listing every TanStack option name without a critical-path graph.
