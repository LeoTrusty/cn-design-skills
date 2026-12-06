---
name: cn-mobile-remote-state
description: >
  This skill should be used when the user asks about mobile remote/server state,
  API cache as source of truth, stale-while-revalidate on apps, query keys,
  whether GET payloads belong in Redux/Bloc/Riverpod, or freshness ownership.
  Model remote data as borrowed snapshots with freshness rules. Use it whenever
  this concern is active, even if they do not name `cn-mobile-remote-state`.
---

# Mobile remote state

Model remote data as **borrowed snapshots**: the authority lives elsewhere
(API, backend, another service). The app caches a copy that can go stale without
being told.

This skill decides **ownership, freshness, and cache shape**. The client API
facade / wire DTO map / retry-cancel-BFF choreography → `cn-mobile-networking`
(including the Edge API catalog + Interaction map; **reuse the same keys** here
for staleTime / identity). Durable offline / conflict → `cn-mobile-offline-sync`.

Mirrors `cn-fe-server-state` with connectivity / process-death / offline deltas
(no SSR/SEO options).

## When to reach for this

- Separating remote entities from UI chrome / drafts (`cn-mobile-client-state`).
- Choosing cache-as-source-of-truth vs ad-hoc fetch-in-effects.
- Setting staleness budgets, identity (query keys), and who may mutate the snapshot.
- Cleaning a global store that holds GET payloads and loading flags.

## When NOT to

- Pure local UI (modals, drafts, tab selection) — `cn-mobile-client-state`.
- Only asking how to fire/retry/cancel requests — `cn-mobile-networking`.
- Conflict resolution / outbox / durable offline queue — `cn-mobile-offline-sync`.
- No remote data yet (YAGNI).

## Clarify first

- **Who owns the truth?** Can it change while the app is backgrounded?
- **Staleness budget** — seconds? minutes? must users see their own writes?
- **Shared across screens?** Same entity in list + detail + badge?
- **Mutation model** — optimistic? wait-for-server? who invalidates whom?
- **Offline** — is a stale cache better than a spinner? (pair offline-sync)
- **Process death** — what must survive kill? (`cn-mobile-app-lifecycle`)

## The options

| Option | Use when |
|--------|----------|
| **Fetch-on-mount, discard** | One-shot screen; no reuse; simplest |
| **Normalized remote cache** (default for apps) | Same remote data reused; need freshness + dedupe |
| **Document / screen cache** | Screen-shaped payloads; rare cross-screen reuse |
| **Realtime subscription mirror** | Push is source of updates; cache is projection |
| **Disk-backed remote cache** | Survive process death / cold start with known staleness |

**Not an option:** treating remote lists as ordinary client-store fields without
stale/invalidation semantics.

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Fetch-on-mount | Zero cache complexity | Refetch storms; flicker on revisit | Second consumer or frequent revisits |
| Normalized cache | Dedupe, share, SWR UX, single identity | Key + invalidation discipline | Team cannot agree on keys / entities explode |
| Document cache | Matches API screens 1:1 | Duplicate entities; hard partial updates | Same entity edited from multiple entry points |
| Realtime mirror | Low perceived lag | Connection/backoff; reconcile with REST | Push unavailable or mostly read-rarely data |
| Disk-backed | Survives kill; faster cold path | Stale-on-disk risk; migration cost | Must show something before network |

## Behavior under stress

- **Silent staleness:** another writer changed the server; UI shows yesterday.
  *Mitigate:* staleTime + refetch on foreground/reconnect; invalidate on mutation.
- **Cache as second database:** divergent shapes, manual merges, lost updates.
  *Mitigate:* one cache policy; normalize by id; mutations return or invalidate.
- **Thundering refetch:** many observers mount or app foregrounds → origin spike.
  *Mitigate:* raise staleTime; coalesce; backoff; don't poll everything.
- **Optimistic lie:** UI commits, server rejects → user trusts wrong state.
  *Mitigate:* rollback; disable conflicting controls; `cn-mobile-error-ux`.
- **Memory growth:** inactive queries never GC'd; huge lists kept forever.
  *Mitigate:* gcTime; paginate/virtualize (`cn-mobile-runtime-perf`).
- **Disk cache lies after kill:** restored snapshot older than user expects.
  *Mitigate:* stamp age; SWR on resume; pair lifecycle + networking.

**Monitor:** cache hit vs network, invalidation fan-out, error/retry rate,
payload size, inactive query count.

## How to apply

1. Confirm remote ownership (Clarify). If UI-owned → `cn-mobile-client-state`.
2. Pick cache style (default: normalized remote cache for multi-screen apps).
3. Set identity (keys / entity ids), staleTime, gcTime, mutation→invalidate map.
4. Define freshness per family (profile ≠ live ticker ≠ offline queue).
5. Stress silent staleness, foreground refetch storms, optimistic failure.
6. Platform named → `references/providers/<platform>.md`.
7. Show `Decision | Solves | Worsens | Change it when…`.

## Dos and don'ts

**Do**
- Treat the cache as a snapshot with an explicit freshness budget.
- Key by resource identity + parameters that change the response.
- Invalidate (or update) on successful mutation affecting that identity.
- Prefer SWR UX: show cached data, refresh in background when stale.

**Don't**
- Don't duplicate remote entities into Bloc/Redux/Riverpod "for global access".
- Don't copy query results into a client store on every success — keep the
  cache as source of truth; client holds ids / UI chrome only.
- Don't use one global staleTime for all families.
- Don't invent loading/error flags in a client store that mirror the cache.
- Don't claim strong consistency from a client cache alone.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Staleness budget (s) | Drives staleTime / polling / foreground refetch |
| Screens sharing one entity | ≥2 → shared cache; 1 → fetch-on-mount may suffice |
| Mutation rate vs read rate | Write-heavy → tighter invalidation; careful optimism |
| Payload size / list length | Large → pagination + partial keys |
| Observer fan-out on one key | High → coalesce; avoid aggressive polling |
| Survive process death? | Disk-backed + age stamp |

## Choosing a provider

Default to the generic recipe above. If the user names a platform, read
`references/providers/<platform>.md`. If no file exists, the generic recipe is
the answer — do not invent APIs.

## Related building blocks

- `cn-mobile-client-state` — *pairs with* (ownership boundary)
- `cn-mobile-networking` — *implements* fetch/invalidation/concurrency knobs
- `cn-mobile-offline-sync` — *escalates* when durable queue / conflict appears
- `cn-mobile-error-ux` — *surfaces* empty/error/retry for cache misses & failures
- `cn-mobile-navigation` — *supplies* params that belong in cache keys
- `cn-mobile-app-lifecycle` — *triggers* resume refetch / disk restore
- `cn-mobile-runtime-perf` — *escalates* when large cached lists hurt render

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
