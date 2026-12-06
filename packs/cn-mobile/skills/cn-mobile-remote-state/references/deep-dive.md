# cn-mobile-remote-state — deep dive

## Boundary with neighboring blocks

| Concern | Owner |
|---------|-------|
| Ownership / freshness / cache shape / tiers | **this skill** |
| Retry / cancel / pagination / connectivity pause | `cn-mobile-networking` |
| Outbox / conflict / durable offline | `cn-mobile-offline-sync` |
| UI chrome / drafts / selection | `cn-mobile-client-state` |
| Foreground resume / process death / cold shell | `cn-mobile-app-lifecycle` |
| Decode / RSS / TTID cost of hydrate | `cn-mobile-runtime-perf` |

## staleTime vs gcTime（TanStack vocabulary; Fork-safe）

| Knob | Question it answers | Too low | Too high |
|------|---------------------|---------|----------|
| **staleTime** | “May I show this without refetch?” | Refetch storms / focus spam | Silent staleness |
| **gcTime** (ex-cacheTime) | “How long keep unused entry in memory?” | Remount always network | RSS growth / OOM |

Defaults in popular libraries are often **aggressive** (stale immediately) — set
per **family**, never one global value for flags + feed + profile.

## Disk dehydrate checklist

1. Persist **critical keys only** (home shell, session profile) — not the world.  
2. Store **writtenAt / maxAge**; on hydrate drop expired before paint.  
3. Align QueryClient (or equivalent) **gcTime ≥ persist lifetime** during hydrate
   or restored entries vanish immediately (persist plugin footgun).  
4. After paint: SWR / resume refetch for stale families.  
5. Never treat dehydrate as multi-writer offline truth → `offline-sync`.

## Image tier (quick)

Memory LRU ≠ disk LRU. Cap both; decode to view size. Image cache is **not**
entity SoT — list ids still live in remote/offline tiers.

## Interview-shaped traps

- Dumping all GET JSON into a global Bloc/Redux "so every screen can read it"
  without stale/invalidation semantics.
- One global `staleTime` for flags, profile, and live feed.
- Claiming consistency from a client cache after background kill.
- “We have disk cache” without saying **which tier** (HTTP vs query dehydrate vs outbox).
- Equating `Cache-Control: no-store` with app `staleTime: 0` (related idea, different layer).

## Sources (distill)

- TanStack Query — [Important Defaults](https://tanstack.com/query/latest/docs/framework/react/guides/important-defaults)
- TanStack Query — [persistQueryClient](https://tanstack.com/query/latest/docs/framework/react/plugins/persistQueryClient)
