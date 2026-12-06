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
- **Domain lifecycle fields?** Status enums like `order.status` are **remote
  snapshots** — not UI chrome. Interaction phases (`submitting`) stay in
  `cn-mobile-client-state`; do not merge them into the entity status string.
- **Which cache tier?** Memory remote vs disk dehydrate vs offline warehouse vs image?
- **Staleness vs retention** — fresh window (`staleTime`) ≠ keep-in-memory (`gcTime`)?
- **Shared across screens?** Same entity in list + detail + badge?
- **Mutation model** — optimistic? wait-for-server? who invalidates whom?
- **Offline** — is a stale cache better than a spinner? (pair offline-sync)
- **Process death / cold TTID** — what must paint before network? (`app-lifecycle`, `runtime-perf`)

## Cache boundary map（必画；禁止混为一谈）

| Tier | What it is | Owner | Not |
|------|------------|-------|-----|
| **UI / client** | Selection, drafts, chrome | `client-state` | GET entity dumps |
| **Remote memory cache** | Borrowed snapshots + keys | **this skill** | Durable write queue |
| **Remote disk dehydrate** | Persist query snapshots for cold shell | **this skill** + lifecycle | Offline multi-writer truth |
| **Offline working copy / outbox** | Local authority + durable intents | `offline-sync` | “Just HTTP disk cache” |
| **Image memory / disk** | Bitmap pools / disk LRU | runtime-perf budgets + image stack | Query entity SoT |
| **HTTP / CDN Cache-Control** | Transport intermediaries | networking / edge | App `staleTime` policy |

Designs with remote IO should name **which tiers exist** and the **max age / size** for disk+image.

## The options

| Option | Use when |
|--------|----------|
| **Fetch-on-mount, discard** | One-shot screen; no reuse; simplest |
| **Normalized remote cache** (default for apps) | Same remote data reused; need freshness + dedupe |
| **Document / screen cache** | Screen-shaped payloads; rare cross-screen reuse |
| **Realtime subscription mirror** | Push is source of updates; cache is projection |
| **Disk-backed remote cache** | Survive process death / faster cold **TTID** shell with known staleness |
| **Per-family staleTime** (default) | Different freshness budgets (profile ≠ live ticker ≠ flags) |
| **Bounded gcTime / eviction** | Memory pressure; inactive queries must die |
| **Persist dehydrate with maxAge** | Cold shell needs disk; must drop too-old snapshots on hydrate |

**Not an option:** treating remote lists as ordinary client-store fields without
stale/invalidation semantics. **Not an option:** one global staleTime for all families.

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Fetch-on-mount | Zero cache complexity | Refetch storms; flicker on revisit | Second consumer or frequent revisits |
| Normalized cache | Dedupe, share, SWR UX, single identity | Key + invalidation discipline | Team cannot agree on keys / entities explode |
| Document cache | Matches API screens 1:1 | Duplicate entities; hard partial updates | Same entity edited from multiple entry points |
| Realtime mirror | Low perceived lag | Connection/backoff; reconcile with REST | Push unavailable or mostly read-rarely data |
| Disk-backed | Cold shell / survives kill | Stale-on-disk; migrate; hydrate bugs | Must be fresh → tighten maxAge + resume SWR |
| Per-family staleTime | Correct freshness | More knobs | Families truly share one budget (rare) |
| Bounded gcTime | Caps RSS | Remount refetch | Users thrash same screens → raise carefully |
| Persist + maxAge | TTID shell without network | Lying disk if age ignored | Persist only critical keys; drop expired |

## Behavior under stress

- **Silent staleness:** another writer changed the server; UI shows yesterday.
  *Mitigate:* staleTime + refetch on foreground/reconnect; invalidate on mutation.
- **staleTime confused with gcTime:** “still on screen” vs “allowed to refetch”.
  *Mitigate:* staleTime = freshness; gcTime = memory retention after unused (TanStack vocabulary).
- **Cache as second database:** divergent shapes, manual merges, lost updates.
  *Mitigate:* one cache policy; normalize by id; mutations return or invalidate.
- **Thundering refetch:** many observers mount or app foregrounds → origin spike.
  *Mitigate:* raise staleTime; coalesce; backoff; don't poll everything.
- **Optimistic lie:** UI commits, server rejects → user trusts wrong state.
  *Mitigate:* rollback; disable conflicting controls; `cn-mobile-error-ux`.
- **Client domain FSM as SoT:** UI applies `paid→shipped` locally without ack.
  *Mitigate:* only update domainStatus from mutation response / invalidate /
  refetch; client tables gate UX only (`cn-mobile-client-state`).
- **Stale action affordances:** cache says `pending_payment` while server already
  `paid`. *Mitigate:* tighter staleTime on hot journeys; disable while
  reconciling; refetch on foreground after mutations.
- **Memory growth:** inactive queries never GC'd; huge lists kept forever.
  *Mitigate:* gcTime; paginate/virtualize (`cn-mobile-runtime-perf`).
- **Disk cache lies after kill:** restored snapshot older than user expects.
  *Mitigate:* stamp age / maxAge on hydrate; SWR on resume; banner if beyond policy.
- **Tier collapse:** offline outbox treated as remote cache (or HTTP cache as SoT).
  *Mitigate:* redraw boundary map; outbox ≠ dehydrate ≠ Cache-Control.
- **Persist everything:** disk bloat; slow hydrate hurts TTID.
  *Mitigate:* persist critical keys only; size budget.

**Monitor:** cache hit vs network, invalidation fan-out, error/retry rate,
payload size, inactive query count, disk cache size/age, hydrate time vs TTID.

## How to apply

1. Confirm remote ownership (Clarify). If UI-owned → `cn-mobile-client-state`.
2. Draw **cache boundary map** (tiers above).
3. Pick cache style (default: normalized remote cache for multi-screen apps).
4. Set identity (keys), **per-family staleTime**, **gcTime**, mutation→invalidate map.
5. If cold shell needed → disk dehydrate + **maxAge** + resume SWR (`lifecycle`).
6. Stress silent staleness, foreground storms, disk lies, tier collapse.
7. Platform named → `references/providers/<platform>.md`.
8. Show `Decision | Solves | Worsens | Change it when…`.

## Dos and don'ts

**Do**
- Treat the cache as a snapshot with an explicit freshness budget.
- Key by resource identity + parameters that change the response.
- Invalidate (or update) on successful mutation affecting that identity.
- Prefer SWR UX: show cached data, refresh in background when stale.
- Separate **staleTime** (fresh?) from **gcTime** (still in memory?).
- Stamp **age** on anything restored from disk.

**Don't**
- Don't duplicate remote entities into Bloc/Redux/Riverpod "for global access".
- Don't copy query results into a client store on every success — keep the
  cache as source of truth; client holds ids / UI chrome only.
- Don't use one global staleTime for all families.
- Don't invent loading/error flags in a client store that mirror the cache.
- Don't claim strong consistency from a client cache alone.
- Don't equate HTTP Cache-Control / CDN with app query cache policy.
- Don't use remote disk dehydrate as a substitute for offline-sync outbox.
- Don't treat cached `status` + local CTA rules as authorization — server must
  reject illegal domain transitions.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Staleness budget (s) | Drives staleTime / polling / foreground refetch |
| gcTime / inactive retention | Memory vs remount refetch |
| Disk maxAge / hydrate ms | Cold TTID shell honesty |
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
