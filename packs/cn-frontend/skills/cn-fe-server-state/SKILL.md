---
name: cn-fe-server-state
description: >
  This skill should be used when the user asks about server state, remote cache,
  React Query, SWR, cache as source of truth, stale-while-revalidate, or whether
  API data belongs in Redux/Zustand. Model remote data as server state with
  freshness and ownership rules. Use it whenever this concern is active, even if
  they do not name `cn-fe-server-state`.
---

# Server state

Model remote data as **borrowed snapshots**: the authority lives elsewhere
(API, DB, another service, or any async source you do not own). The UI caches a
copy that can go stale without the app being told.

This skill decides **ownership, freshness, and cache shape**. How to fetch,
dedupe, and invalidate in flight → `cn-fe-data-fetching` (including the Edge
API catalog + Interaction map; **reuse the same keys** here for staleTime /
identity).

## When to reach for this

- Separating remote entities from UI chrome / drafts (`cn-fe-client-state`).
- Choosing cache-as-source-of-truth vs ad-hoc fetch-in-effects.
- Setting staleness budgets, identity (query keys), and who may mutate the snapshot.
- Cleaning a global store that holds GET payloads and loading flags.

## When NOT to

- Pure local UI (modals, drafts, sidebar) — `cn-fe-client-state`.
- Only asking "how do I fire the request / retry / cancel" — `cn-fe-data-fetching`.
- No remote data yet (YAGNI).

## Clarify first

- **Who owns the truth?** Can it change while this tab is idle?
- **Domain lifecycle fields?** Status enums like `order.status` are **remote
  snapshots** here — not UI chrome. Client interaction phases (`submitting`)
  stay in `cn-fe-client-state`; do not merge them into the entity status string.
- **Staleness budget** — seconds? minutes? must users see their own writes?
- **Shared across screens?** Same entity shown in list + detail + badge?
- **Mutation model** — optimistic? wait-for-server? who invalidates whom?
- **Offline / multi-tab** — is a stale cache better than a spinner?

## The options

| Option | Use when |
|--------|----------|
| **Fetch-on-mount, discard** | One-shot screen; no reuse; simplest possible |
| **Normalized server cache** (default for apps) | Same remote data reused; need freshness + dedupe |
| **Document / page cache** | Page-shaped payloads; rare cross-screen reuse |
| **Realtime subscription mirror** | Push is source of updates; cache is projection |
| **SSR/RSC payload as initial cache** | First paint from server; client hydrates then owns freshness |
| **Indexable HTML payload** | Public SEO routes need title/body in first response |

**Not an option:** treating remote lists as ordinary client-store fields without
stale/invalidation semantics.

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Fetch-on-mount | Zero cache complexity | Refetch storms; no cross-screen share; flicker | Second consumer appears or navigation revisits often |
| Normalized cache | Dedupe, share, SWR UX, single identity | Key design + invalidation discipline | Team cannot agree on keys / entities explode into custom graphs |
| Document cache | Matches API pages 1:1 | Duplicate entities across pages; hard partial updates | Same entity edited from multiple entry points |
| Realtime mirror | Low perceived lag | Connection/backoff complexity; reconcile with REST | Push unavailable or mostly read-rarely data |
| SSR initial | Fast first paint; SEO | Hydration mismatch risk; must define post-hydrate policy | App is authenticated SPA with no SSR need |

## Behavior under stress

- **Silent staleness:** another writer changed the server; UI shows yesterday.
  *Mitigate:* staleTime + refetch on focus/reconnect; invalidate on mutation;
  optional polling for hot views.
- **Cache as second database:** divergent shapes, manual merges, lost updates.
  *Mitigate:* one cache library/policy; normalize by id; mutations return or
  invalidate canonical queries.
- **Thundering refetch:** many observers mount or window focuses → origin spike.
  *Mitigate:* raise staleTime; coalesce; backoff; don't set refetchInterval globally.
- **Optimistic lie:** UI commits, server rejects → user trusts wrong state.
  *Mitigate:* rollback path; disable conflicting controls; surface error UX
  (`cn-fe-error-ux`).
- **Client domain FSM as SoT:** UI applies `paid→shipped` locally without ack.
  *Mitigate:* only update domainStatus from mutation response / invalidate /
  refetch; client transition tables gate UX only (`cn-fe-client-state`).
- **Stale action affordances:** cache says `pending_payment` while server already
  `paid` → cancel still shown. *Mitigate:* tighten staleTime on hot journeys;
  disable actions while reconciling; refetch on focus after mutations.
- **Memory growth:** inactive queries never GC'd; huge lists kept forever.
  *Mitigate:* gcTime; paginate/virtualize display (`cn-fe-rendering-perf`);
  don't cache unbounded history.
- **Prefetch without dehydrate:** SSR HTML and client cache diverge → refetch or
  mismatch. *Mitigate:* dehydrate → hydrate boundary; per-request QueryClient.
- **Personalized HTML indexed:** unique URLs per user dilute SEO.
  *Mitigate:* public shell SSR; personal bits client/noindex.
- **SW as second server cache:** offline Cache Storage diverges from Query keys.
  *Mitigate:* treat SW as explicit shell/asset layer; app freshness stays here;
  document what is offline-readable (`cn-fe-error-ux`, `cn-fe-scaling-evolution`).

**Monitor:** cache hit vs network, invalidation fan-out, error/retry rate,
payload size, inactive query count.

## How to apply

1. Confirm remote ownership (Clarify). If UI-owned, stop → `cn-fe-client-state`.
2. Pick cache style from the table (default: normalized server cache for multi-screen apps).
3. Set **identity** (keys / entity ids), **staleTime**, **gcTime**, mutation→invalidate map.
4. Define freshness per family (user profile ≠ live stock ticker).
5. Stress silent staleness, refetch storms, optimistic failure.
6. Platform named → `references/providers/<platform>.md`.
7. Show `Decision | Solves | Worsens | Change it when…`.

## Dos and don'ts

**Do**
- Treat the cache as a snapshot with an explicit freshness budget.
- Key by resource identity + parameters that change the response.
- Invalidate (or update) on successful mutation affecting that identity.
- Prefer SWR UX: show cached data, refresh in background when stale.

**Don't**
- Don't duplicate server entities into Redux/Zustand "for global access".
- Don't `setState(query.data)` into a client store on every success — keep the
  cache as source of truth; client holds ids / UI chrome only.
- Don't use one global staleTime for all families (flags ≠ live stock).
- Don't invent loading/error flags in a client store that mirror the cache.
- Don't claim strong consistency from a client cache alone.
- Don't treat cached `status` + local button rules as authorization — server
  must reject illegal domain transitions.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Staleness budget (s) | Drives staleTime / polling / focus refetch |
| Screens sharing one entity | ≥2 → shared cache; 1 → fetch-on-mount may suffice |
| Mutation rate vs read rate | Write-heavy → tighter invalidation; careful optimism |
| Payload size / list length | Large → pagination + partial keys; watch structural share cost |
| Observer fan-out on one key | High → coalesce; avoid aggressive refetchInterval |
| Inactive retention need | gcTime; drop unused detail caches |

## Choosing a provider

Default to the generic recipe above. If the user names a platform, read
`references/providers/<platform>.md`. If no file exists, the generic recipe is
the answer — do not invent APIs.

## Related building blocks

- `cn-fe-client-state` — *pairs with* (ownership boundary)
- `cn-fe-data-fetching` — *implements* fetch/invalidation/concurrency knobs
- `cn-fe-error-ux` — *surfaces* empty/error/retry for cache misses & failures
- `cn-fe-routing` — *supplies* params that belong in cache keys
- `cn-fe-rendering-perf` — *escalates* when large cached lists hurt render

## References

- `references/providers/generic.md`
- `references/providers/react.md`
- `references/deep-dive.md`
- [TanStack Query — Important Defaults](https://tanstack.com/query/latest/docs/framework/react/guides/important-defaults)
- [What precisely is "server state"?](https://github.com/TanStack/query/discussions/10602)
- [TkDodo — Practical React Query](https://tkdodo.eu/blog/practical-react-query)
