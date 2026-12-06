# cn-mobile-remote-state — provider: rn

RN cache-as-SoT mapping. Keep UI chrome in client state.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Fetch-on-mount discard | One-off `useEffect` fetch — rare |
| Normalized remote cache | **TanStack Query** / **RTK Query** / **Apollo** cache |
| Document / screen cache | Query key = screen payload shape |
| Realtime mirror | WS/subscription → write into same cache |
| Disk-backed remote cache | Persist Query / SQLite snapshot + age; SWR on resume |

## Ownership

| Concern | Prefer |
|---------|--------|
| Entities, lists, mutations, freshness | Query / Apollo cache |
| selectedId, wizard, modal, draft | Zustand / local (`cn-mobile-client-state`) |
| Invalidate after write | Mutation `onSuccess` → invalidate/setQueryData |

Anti-pattern: mirroring GET results into Redux/Zustand as a second cache.

## Fork reminder

Strip TanStack/Apollo names — freshness and identity rules in `SKILL.md` remain.
