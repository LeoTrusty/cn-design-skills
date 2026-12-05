---
name: cn-fe-data-fetching
description: >
  This skill should be used when the user asks about data fetching, invalidation,
  suspense fetching, parallel requests, request deduplication, race conditions,
  pagination, or infinite scroll loading. Pick fetching patterns, invalidation,
  and concurrency for UI data. Use it whenever this concern is active, even if
  they do not name `cn-fe-data-fetching`.
---

# Data fetching

Choose **how** remote snapshots are loaded, deduped, raced, paginated, and
invalidated. Ownership and freshness policy live in `cn-fe-server-state`; this
block owns the **transport choreography**.

## When to reach for this

- Parallel vs sequential loads; waterfalls; prefetch on intent.
- Invalidation maps after mutations; optimistic vs pessimistic UI.
- Pagination / infinite query; abort/race when inputs change.
- Suspense vs explicit loading flags for fetch boundaries.

## When NOT to

- Deciding whether data is client vs server owned — `cn-fe-server-state`.
- Pure render/virtualization of an already-loaded list — `cn-fe-rendering-perf`.
- No network IO in the design (YAGNI).

## Clarify first

- **Critical path** — which fetches block first paint / first interaction?
- **Concurrency** — independent resources? dependent (id from A needed for B)?
- **Input volatility** — search-as-you-type? route param thrash?
- **Mutation blast radius** — which queries must refresh after a write?
- **Failure budget** — retries ok? idempotent? show partial UI?

## The options

| Option | Use when |
|--------|----------|
| **On-demand fetch** (default) | Observer mounts / key changes; simplest |
| **Prefetch on intent** | Hover/focus/route likely; hide latency |
| **Parallel fan-out** | Independent resources on same screen |
| **Sequential / dependent** | Later key needs earlier result |
| **Suspense boundary fetch** | Want declarative loading boundaries |
| **Pagination / infinite** | Large collections; bounded page size |
| **Polling / live** | Freshness cannot wait for focus/mutation |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| On-demand | Simple; no wasted calls | Waterfalls; empty first paint | Intent is predictable → prefetch |
| Prefetch | Snappy navigation | Extra load / wrong guesses | Prefetch hit rate low or costs spike |
| Parallel | Minimal wait for independent data | More simultaneous pressure on API | API concurrency limits / rate limits |
| Sequential | Correct dependent keys | Latency sum; waterfall | Backend can join / BFF can batch |
| Suspense | Cleaner loading trees | Boundary placement skill; error bubbles | Need fine-grained partial paint without boundary redesign |
| Pagination | Bounded work & payload | UX complexity; key design | Users need full-set ops client-side |
| Polling | Keeps hot views fresh | Battery/API cost; thrash | Prefer push or invalidate-on-event |

## Behavior under stress

- **Race / out-of-order:** fast typing shows stale response for older query.
  *Mitigate:* key by input; ignore/abort outdated; takeLatest semantics.
- **Retry storms:** failing endpoint × default retries × many observers.
  *Mitigate:* bounded retry; circuit; don't retry 4xx; jitter.
- **Invalidation fan-out:** one write refetches the world.
  *Mitigate:* precise keys; targeted invalidate; patch cache from mutation result.
- **Waterfall amplify:** layout waits for user waits for list waits for details.
  *Mitigate:* parallelize independents; BFF; defer secondary panels.
- **Duplicate in-flight:** same key fetched N times from N mounts.
  *Mitigate:* dedupe by identity (server-state cache observers).

**Monitor:** in-flight count, duplicate ratio, p95 fetch time, abort rate,
invalidation→refetch count per mutation, error composition (4xx vs 5xx).

## How to apply

1. List fetches on the critical user journey; mark dependencies.
2. Choose on-demand vs prefetch; parallelize independents.
3. Define keys + invalidation map with `cn-fe-server-state` freshness budgets.
4. Add race/abort for volatile inputs; bound retries for idempotent reads.
5. Pick pagination when list length or payload blows budgets
   (`cn-fe-ux-budget` / `cn-fe-rendering-perf`).
6. Platform → `references/providers/<platform>.md`.
7. Decision table in the answer.

## Dos and don'ts

**Do**
- Dedupe by resource identity; one in-flight per key.
- Invalidate the smallest sufficient key set after writes.
- Abort or ignore stale responses when the key changed.
- Prefetch only with measurable intent and a hit-rate story.

**Don't**
- Don't `await` independent calls in series without a dependency.
- Don't retry non-idempotent POSTs blindly.
- Don't refetch the entire app cache on every mutation.
- Don't mix ad-hoc `useEffect` fetch soups with a cache library without a policy.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Round-trips on critical path | Drive parallelize / BFF / prefetch |
| Key change rate (inputs/s) | Drive debounce + race handling |
| Page size / payload KB | Drive pagination thresholds |
| Retry × observers | Storm risk |
| Prefetch hit rate | Keep or cut prefetch |
| Mutation→refetch count | Precision of invalidation |

## Choosing a provider

Default to generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-fe-server-state` — *owns* freshness & cache identity
- `cn-fe-client-state` — *must not* absorb fetch status as fake global state
- `cn-fe-error-ux` — *owns* loading/error/retry presentation
- `cn-fe-routing` — *triggers* loaders / key params
- `cn-fe-ux-budget` — *sets* latency budgets that force prefetch/BFF

## References

- `references/providers/generic.md`
- `references/providers/react.md`
- `references/deep-dive.md`
- TanStack Query guides: Important Defaults, Invalidations, Paginated/Infinite Queries
