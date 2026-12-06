# cn-mobile-client-state — provider: rn

React Native mapping only. Do **not** change generic defaults from RN fashion alone.

## Ladder → APIs

| Generic rung | Typical RN mapping |
|--------------|-------------------|
| Local widget | `useState` / `useReducer` |
| Lifted parent | Parent state + props / callbacks |
| Route / deep-link args | React Navigation `route.params` (ids, not graphs) |
| Scoped feature store | Zustand / Jotai slice, or Context **split by update rate** |
| App-wide ephemeral | Zustand / Redux Toolkit with selectors |
| Persisted prefs | `AsyncStorage` / MMKV for prefs — **not** API entities |

## Context — use and don't

Context is tree DI, not a state library. Prefer for theme, locale, session
**display**, rare flags. Avoid for keystrokes, selection churn, scroll offsets.

## Store vs remote cache

| Need | Lean toward |
|------|-------------|
| Shared chrome / selectedId / wizard | Zustand / RTK / local state |
| Lists, entities, mutations, freshness | TanStack Query / RTK Query / Apollo — **not** client store as SoT |

Anti-pattern: `useEffect(() => setOrders(data), [data])` into Zustand/Redux.

## Form drafts

- Controlled inputs → local state (or form lib local store).
- Reset with remount/`key={entityId}` when switching entities.
- Survive kill only if product requires → pair `cn-mobile-app-lifecycle`.

## Fork reminder

Strip React/Zustand/Redux/Context — the placement ladder in `SKILL.md` still holds.
