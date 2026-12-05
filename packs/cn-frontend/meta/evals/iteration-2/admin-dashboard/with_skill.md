# admin-dashboard — with-skill

Skills composed: `cn-fe-requirements-scoping`, `cn-fe-ux-budget`, `cn-fe-routing`, `cn-fe-view-composition`, `cn-fe-client-state`, `cn-fe-server-state`, `cn-fe-data-fetching`, `cn-fe-rendering-perf`, `cn-fe-error-ux`.

## Turn 1

**Scope:** Journeys — filter orders → open detail drawer → glance KPIs. Out of scope: customer storefront, realtime collab, native.

**Budgets (cn-fe-ux-budget):** INP ≤200ms on filter typing; KPI stale ≤60s; CLS ≤0.1 on drawer/KPI mount; table first paint with skeleton.

**Composition:** Shell layout + feature islands: OrdersTable, OrderDrawer, KpiStrip (`cn-fe-view-composition`).  
**State:** orders/KPIs = server state; filter draft = local client; shareable filters later URL; drawer `selectedId` (`cn-fe-client-state` / `server-state`).  
**Fetch:** `['orders', filters]`, `['order', id]`, `['kpis', range]`; parallel KPIs + table (`cn-fe-data-fetching`).

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Query for orders/KPIs | Dedupe/freshness | Key discipline | One-shot screen with no reuse |
| Local filter draft | Cheap typing | Lost on refresh | Must share/survive → URL |
| Island per KPI strip | Isolate failures later | More boundaries | Single critical KPI only |

**Weakest point:** Unbounded client sort/filter on huge payloads — address in turn 2.

## Turn 2

**Breaks-first (INP ~400ms, 50k rows):** (1) filter state too high → whole page re-render (2) 50k DOM / expensive row work (3) maybe sync filter of full dataset on main thread.

Changes (`cn-fe-rendering-perf`):
1. Colocate filter input; `useDeferredValue` / transition for results.
2. **Do not** load 50k as default — server pagination/cursor + virtualize visible window.
3. Virtualization only after fetch bounded; measure before memo wallpaper.

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Server page/cursor + virtualize | INP + memory | Jump-to-row UX harder | Need full-set client ops → dedicated export path |
| Deferred filter apply | Keeps keystrokes snappy | Brief stale results | Filter must be exact every key |

**Weakest point:** Variable row height + a11y focus in virtual list.

## Turn 3

Shareable filters → URL query (`cn-fe-routing`). KPI failures = section error/retry; table keeps last-good (`cn-fe-error-ux` degrade). Error boundary around KpiStrip only.

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Filters in URL | Share/refresh/back | Long URLs | Secrets/huge blobs → no |
| KPI island degrade | Table survives | Incomplete dashboard | KPI is safety-critical → block |

**Weakest point:** Authz on shared filter links (who can open `?status=…`).

**Skills composed:** scoping, ux-budget, routing, view-composition, client/server-state, data-fetching, rendering-perf, error-ux.
