# cn-fe-client-state — provider: react

React / Next mapping only. Do **not** change generic defaults from React fashion alone.

## Ladder → APIs

| Generic rung | Typical React mapping |
|--------------|----------------------|
| Local | `useState` / `useReducer` |
| Lifted parent | State in parent + props / callbacks |
| URL | Router search params / path segments (see `cn-fe-routing` + React Router / Next) |
| Broadcast channel | `createContext` + provider; **split** contexts by update rate |
| Ephemeral store | Zustand / Jotai (or Redux Toolkit) with **selectors** |
| Persisted prefs | `localStorage` / cookie + careful hydration (Next: avoid mismatch) |

## Context — use and don't

Context is **dependency injection through the tree**, not a state library. State
still lives in `useState` / a store; Context only distributes the value.

**Use for:** theme, locale, current user **display** identity, DI of stable services,
feature flags that change rarely.

**Don't use for:** form field values, hover/selection high-churn, anything updating
many times per second. Context is a broadcast: every consumer re-renders on change.
Split contexts by update rate; memoize provider `value` identity when the object
would otherwise be new each render.

When Context + complex updates grow painful, React docs scale path is
**reducer + context** for a screen; for app-wide high-churn chrome prefer a store
with selective subscribe instead of one mega-context.

## Store choice (only after the ladder says "store")

| Need | Lean toward |
|------|-------------|
| Small shared chrome, minimal boilerplate | Zustand / Jotai |
| Strict update pipeline, DevTools time-travel, large team conventions | Redux Toolkit |
| Remote lists, mutations, stale-while-revalidate | **TanStack Query / SWR** — not Redux/Zustand as the cache |

Redux FAQ still applies: local `useState` is fine; put data in a store when multiple
distant consumers, derived pipelines, or restore/debug value justify it — not by default.

## Form drafts

- Controlled inputs → local state (or a form library's local store).
- Do not `dispatch` every keystroke to Redux/Zustand unless cross-route draft
  recovery is required.
- Reset with `key={entityId}` when switching entities (React "preserving/resetting state").

## High-frequency motion

Pointer/drag coordinates and similar: prefer `useRef` + direct DOM writes when
you do not need React to re-render every event. Putting them in Context/Zustand
amplifies render cost for no UX gain.

## Query ↔ Zustand boundary

```text
TanStack Query / SWR  →  entities, lists, mutations, freshness
Zustand / local       →  selectedId, wizard step, modal, draft text
URL                   →  shareable filters / tab / page
```

Anti-pattern: `useEffect(() => setOrders(data), [data])` into Zustand.

## Next.js notes

- Prefs that affect first paint: plan for SSR/hydration (CSS variables / class on
  `html`, or accept a brief default).
- URL state aligns with App Router searchParams; keep sensitive drafts out of the URL.

## Fork reminder

Removing the words React/Zustand/Redux/Context — the placement ladder in
`SKILL.md` must still hold. If a claim only works for one library's API, keep it
in this file, not in the skill body.
