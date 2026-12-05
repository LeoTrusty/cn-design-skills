# cn-fe-server-state — provider: react

React / Next mapping. Do not rewrite generic defaults from library fashion alone.

## Default stack mapping

| Concern | Prefer |
|---------|--------|
| Server cache + observers | TanStack Query or SWR |
| UI-only global chrome | Zustand/Jotai/Context — **not** Query |
| First HTML payload | RSC / `getServerSideProps` / loader → dehydrate into Query |

## TanStack Query knobs → forces

| Force | Option |
|-------|--------|
| Fresh window | `staleTime` (default `0` = immediately stale; still serves cache + may refetch) |
| Never auto-refetch until invalidate | `staleTime: Infinity` |
| Immutable for session (flags) | `staleTime: 'static'` (blocks even invalidate-driven refetch semantics — see docs) |
| Drop unused | `gcTime` (default 5 minutes) |
| Focus / reconnect refresh | `refetchOnWindowFocus` / `refetchOnReconnect` (on when stale) |
| Retries | default 3 with backoff — tune for idempotent GETs vs noisy APIs |

Defaults are aggressive: know them before fighting "extra" refetches.

## SWR notes

Similar SWR mental model (`revalidateOnFocus`, dedupe). Map identity to `key`;
mutate/revalidate on writes. Same ownership rules as Query.

## Next.js

- App Router: prefer fetching in Server Components for first paint; use client
  Query for interactive freshness after hydrate.
- Avoid dual sources of truth (RSC prop tree **and** a divergent client cache)
  without an explicit handoff (dehydrate/hydrate or pass `initialData`).

## Fork reminder

Strip React/Query/SWR names — freshness, identity, and mutation contracts in
`SKILL.md` must still decide the design.
