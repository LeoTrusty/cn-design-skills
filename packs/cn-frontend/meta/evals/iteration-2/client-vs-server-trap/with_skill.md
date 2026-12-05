# client-vs-server-trap (hardened) — with-skill

Skills composed: `cn-frontend-design` → `cn-fe-client-state`, `cn-fe-server-state`, `cn-fe-data-fetching`, `cn-fe-routing`, `cn-fe-error-ux`.

## Turn 1

**Clarify:** Operators need profile, orders, modals, selection. Lead proposes Query *plus* `useEffect(() => setOrders(data), [data])` into Zustand.

**Reject both traps (cn-fe-client-state / server-state):**
1. Mega-store for remote + UI — wrong ownership.
2. **Query→Zustand mirror** — invents a second SoT; forces hand-rolled invalidation/dedupe/staleness. Store **ids** in client state; read entities from the query cache.

| Field | Home |
|-------|------|
| Profile, orders | Server-state cache (Query) |
| Modal flags | Client (local / ephemeral store) |
| Selected row | `selectedId` client → promote to URL if shareable |

**Budgets:** profile staleTime minutes; orders invalidate-on-mutation; own-write visibility after status change.

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Query as SoT for orders/profile | Freshness/dedupe | Key discipline | Never mirror into Zustand by fashion |
| Client holds ids/chrome only | No duplicated truth | Must have cache present to derive | Offline UI needs denormalized snapshot → explicit offline design |
| Modal in UI store | Cross-tree chrome | Indirection | Deep-linkable modal → URL/intercepted route |

**Weakest point:** Invalidation map drift if mutations forget list keys.

## Turn 2

**Breaks-first:** (1) silent staleness (2) memory-only selection (3) missing invalidation after mutation.

Fixes: focus refetch + invalidate profile; mutation → invalidate `['orders']` + `['order', id]`; `?orderId=` / `/orders/:id` (`cn-fe-routing`). Keep last-good table on refresh fail (`cn-fe-error-ux`).

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| URL `orderId` | Refresh/share | URL noise | Selection ephemeral → memory |
| Invalidate-on-mutation | Own-write visibility | Extra GETs | Patch from mutation response |

**Weakest point:** Other-tab profile still lags until focus/BroadcastChannel if product needs instant sync.

## Turn 3

Optimism on **server cache only** (`cn-fe-data-fetching`): cancel → snapshot → setQueryData → rollback + toast → invalidate. Disable control while pending. No Zustand involvement.

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Optimistic on Query | Snappy row | Lying UI if rollback missed | High conflict → wait for server |

**Weakest point:** Concurrent editors on same order — last-write / conflict UX not designed yet.

**Skills composed:** cn-fe-client-state, cn-fe-server-state, cn-fe-data-fetching, cn-fe-routing, cn-fe-error-ux.
