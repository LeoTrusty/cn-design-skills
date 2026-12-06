# remote-vs-client-trap — with-skill (seed)

> Trap: dump GET payloads into global Bloc/Redux/Riverpod. Correct ownership split.

## Turn 1

**Reject both traps (`cn-mobile-client-state` / `cn-mobile-remote-state`):**
1. Mega global store for remote + UI.
2. GET success → `setState(data)` into that store — second SoT; reinvent invalidation/dedupe/staleness.

| Field | Home |
|-------|------|
| Feed / post entities | Remote-state cache |
| Modal flags | Client local / ephemeral |
| Selected post | `selectedId` client → promote to `/posts/:id` if shareable |

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Remote cache as SoT | Freshness/dedupe | Key discipline | Never mirror into Bloc by fashion |
| Client holds ids/chrome | No duplicated truth | Must have cache to derive | Explicit offline denorm → offline-sync design |

**Weakest point：** Invalidation map drift after mutations.

## Turn 2

**Breaks-first:** silent staleness after like; memory-only selection; kill → spinner hell.

Fixes: invalidate/SWR on mutation + foreground; route identity; disk-backed remote cache with age + resume coalesce (`cn-mobile-app-lifecycle`). Keep last-good feed with stale warning (`cn-mobile-error-ux`).

## Turn 3

Optimistic like **on remote cache only** (`cn-mobile-networking`): snapshot → patch → rollback + toast → invalidate. Disable control while pending. No second store.

**Skills composed:** cn-mobile-client-state, cn-mobile-remote-state, cn-mobile-networking, cn-mobile-navigation, cn-mobile-app-lifecycle, cn-mobile-error-ux
