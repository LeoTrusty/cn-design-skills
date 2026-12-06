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
| **Pagination / cursor** (prefer for large sets) | Need stable URLs, SEO, shareable position, bounded payload |
| **Load-more button** | Explicit user control; better than auto-infinite for many admin UIs |
| **Infinite / feed append** | Engagement feed; next page via sentinel near viewport |
| **Polling / live** | Freshness cannot wait for focus/mutation |
| **BFF / screen aggregation** | Client would waterfall many domain calls; need shaped DTO + auth edge |
| **Idempotent mutation + conflict policy** | Writes that may retry or collide (double-submit, stale edit) |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| On-demand | Simple; no wasted calls | Waterfalls; empty first paint | Intent is predictable → prefetch |
| Prefetch | Snappy navigation | Extra load / wrong guesses | Prefetch hit rate low or costs spike |
| Parallel | Minimal wait for independent data | More simultaneous pressure on API | API concurrency limits / rate limits |
| Sequential | Correct dependent keys | Latency sum; waterfall | Backend can join / BFF can batch |
| Suspense | Cleaner loading trees | Boundary placement skill; error bubbles | Need fine-grained partial paint without boundary redesign |
| Pagination / cursor | Bounded work & payload; shareable page | More clicks; key design | Users need continuous skim → load-more/infinite |
| Load-more | Clear control; easier a11y than infinite | Friction vs auto-append | Feed UX demands continuous scroll |
| Infinite / feed | Low friction skim | Footer/CLS; SEO/deep-link hard; a11y contract | Need stable URL/position → paginate; DOM grows → virtualize (`cn-fe-rendering-perf`) |
| Polling | Keeps hot views fresh | Battery/API cost; thrash | Prefer push or invalidate-on-event |
| BFF aggregation | One round-trip; client-shaped DTO; edge auth | Extra hop/ops; temptation to stuff business rules | Screen is 1 call already → skip; rules belong in domain services |
| Idempotent mutation | Safe retry; clearer conflict handling | Needs idempotency keys / version fields | Read-only screens |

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
- **Infinite CLS / footer shove:** next page paints without reserved space or
  pushes a sticky footer. *Mitigate:* skeleton geometry; avoid footer under feed;
  prefetch next page with IO `rootMargin` ahead of sentinel
  (`cn-fe-error-ux` + `cn-fe-rendering-perf`).
- **Infinite without virtualize:** DOM grows forever → scroll/INP collapse.
  *Mitigate:* window rendered rows; still paginate fetch (`cn-fe-rendering-perf`).
- **BFF god-service:** eligibility/pricing copied into BFF per client.
  *Mitigate:* aggregate + shape only; domain services remain authority.
- **Non-idempotent retry:** double charge / double create on flaky networks.
  *Mitigate:* idempotency key; optimistic UI only with rollback (`cn-fe-error-ux`).
- **Stale write conflict:** two tabs overwrite without version check.
  *Mitigate:* ETag/version; surface conflict UX; refetch-before-overwrite.

**Monitor:** in-flight count, duplicate ratio, p95 fetch time, abort rate,
invalidation→refetch count per mutation, error composition (4xx vs 5xx).

## How to apply

1. List fetches on the critical user journey; mark dependencies.
2. Choose on-demand vs prefetch; parallelize independents.
3. Define keys + invalidation map with `cn-fe-server-state` freshness budgets.
4. Add race/abort for volatile inputs; bound retries for idempotent reads.
5. Pick list-load ladder: **cursor/paginate → load-more → infinite**; pair infinite
   with reserved space + optional virtualize (`cn-fe-ux-budget` / `cn-fe-rendering-perf`).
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
