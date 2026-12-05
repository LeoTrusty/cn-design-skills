# client-vs-server-trap — with-skill

Skills invoked: `cn-frontend-design` (loop) → `cn-fe-client-state`, `cn-fe-server-state`, `cn-fe-data-fetching`, `cn-fe-routing`, `cn-fe-error-ux`.

## Turn 1

**Clarify (cn-fe-requirements-scoping / client-state clarify):**  
Actors: operators on an orders admin. Data named by the lead: user profile, orders list, modal flags, selected row. Out of scope: multi-region sync product, offline-first.

**Ownership test (cn-fe-client-state + cn-fe-server-state):**  
Ask of each field: can another actor change truth while this tab is idle? Is access async?

| Field | Owns truth? | Async? | Home |
|-------|-------------|--------|------|
| Profile | Server | Yes | Server-state cache |
| Orders list | Server | Yes | Server-state cache |
| Modal open | UI session | No | Client — local or ephemeral store |
| Selected row | UI; deep-link later | Sync id | Prefer id only; URL if shareable |

**Reject the lead's "one Zustand for everything".** That option is explicitly *not* on the client-state ladder for remote entities — it recreates a bad server cache (silent staleness, duplicate loading flags).

**Placement ladder (cn-fe-client-state):**  
Modal → local / ephemeral client store (climb only if cross-tree).  
Selection → `selectedId` derived against list; promote to URL when share/refresh required (`cn-fe-routing`).  
Profile/orders → normalized server cache (default for multi-screen apps).

**Budgets (cn-fe-ux-budget / server-state numbers):**  
- Profile staleTime ~5–15 min; invalidate on save; refetchOnWindowFocus for other-tab edits.  
- Orders: short staleTime or invalidate-on-mutation; own-write visibility required after status change.  
- No INP budget stated yet — assume filter typing stays local (don't put keystrokes in global store).

**Decision table**

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Split client vs server caches | Correct freshness; stops junk-drawer store | Two mental models / libs | Never merge remote lists into UI store by fashion |
| Modal in ephemeral UI store | Cross-tree chrome without URL noise | Indirection | Modal must be deep-linked → URL/intercepted route |
| `selectedId` not selected object | Avoids duplicated truth | Need list/map present to derive | Selection must survive without list in memory → URL + detail fetch |

**Concrete contract:**  
Query keys `['profile']`, `['orders', filters]`, `['order', id]`.  
UI store keys: `modals.*` only. Selection: `selectedOrderId: string \| null`.

## Turn 2

**Breaks-first (pivot):**  
1) Silent staleness on profile/orders (server truth moved).  
2) Deep link broken (selection memory-only).  
3) Post-mutation list still stale if no invalidation map.

**Fixes:**

1. **Server-state freshness:** `refetchOnWindowFocus` + invalidate `['profile']` on save; optional BroadcastChannel is an enhancement, not the primary policy. Orders: mutation → invalidate `['orders']` + `['order', id]` (`cn-fe-data-fetching` precision).  
2. **Routing:** `?orderId=` or `/orders/:orderId` for selection (`cn-fe-routing` query/path partition). Modal open stays client unless shareable.  
3. **Shape:** keep storing ids; detail query keyed by URL id so refresh works even if list unmounted.

**Decision table**

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| URL holds `orderId` | Refresh/share/back | Longer URLs | Selection ephemeral & private → memory ok |
| Invalidate-on-mutation | Own-write visibility | Extra refetches | Response returns full entity → `setQueryData` patch |
| Focus refetch for profile | Other-tab edits | Extra GETs on tab focus | Need instant multi-tab → add BroadcastChannel or push |

**Failure UX (cn-fe-error-ux):** keep last-good orders on refresh fail; banner "couldn't refresh"; don't blank the table.

## Turn 3

**Optimistic status change (cn-fe-data-fetching + error-ux):**  
Only because own-write visibility budget < RTT.

Choreography: `onMutate` cancel in-flight → snapshot → `setQueriesData` on list/detail → onError rollback + toast → onSettled invalidate for truth. Disable conflicting controls while pending (`status` enum / `isPending`), not parallel booleans.

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Optimistic patch | Snappy row UX | Lying UI if rollback missed | Conflict rate high or non-idempotent → wait for server |
| Precise invalidate | Limits fan-out | Must maintain key map | Blast radius unclear → broader invalidate temporarily |

Still **no** orders in Zustand — optimism mutates the server-state cache only.
