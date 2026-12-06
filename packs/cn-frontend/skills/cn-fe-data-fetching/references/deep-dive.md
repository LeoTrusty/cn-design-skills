# Data fetching — deep dive

## Client API interaction layer（接口交互层）

Designs with any remote IO must name this surface even when **BFF = skip**.

| Concern | Owns | Does not own |
|---------|------|--------------|
| URL / method / headers / wire JSON | API facade / data client | Views, client-store |
| DTO ↔ domain / cache model map | Facade (or adjacent mapper) | UI widgets |
| Typed transport errors (incl. 200+error body) | Facade → `cn-fe-error-ux` | Ad-hoc string toasts |
| Retry / cancel / timeout policy | This skill (choreography knobs) | Per-component copy-paste |
| Cache identity / staleTime | `cn-fe-server-state` | Facade as second cache |
| Authz / pricing rules | Domain services | BFF or UI |

**Default recipe:** UI observes server-state → facade performs IO → map wire →
upsert cache. RSC/loaders may call the same facade (or shared domain clients)
for first paint; hydrate into the same keys.

**Cache shape hint:**

| Edge contract | Prefer server-state option |
|---------------|----------------------------|
| Screen-shaped BFF / loader DTO | Document / screen cache |
| Entity / resource APIs | Normalized remote cache |

## Output templates（设计稿直接贴）

### A. Edge API catalog

```md
| op id | Method + path | kind | request (wire) | response (wire) | auth | notes |
|-------|---------------|------|----------------|-----------------|------|-------|
| catalog.list | GET /v1/products | query | { cursor, q?, sort? } | { items[], nextCursor? } | public | SEO list |
| product.get | GET /v1/products/{id} | query | — | ProductDto | public | PDP entity |
| stock.get | GET /v1/stock/{skuId} | query | — | { skuId, qty } | public | short stale |
| cart.add | POST /v1/cart/items | mutation | { skuId, qty, idempotencyKey } | CartDto | session | |
| pdp.loader | (server) product.get + stock.get + slots | loader-join | skuId | PdpScreenDto | — | RSC parallel; not a god-BFF |
```

- BFF **on**：path 写 BFF 表面，notes 写聚合了哪些 domain。
- BFF **skip** + RSC join：用 `loader-join` 行标明服务端拼屏，仍列出底层 domain ops。

### B. Interaction map（TanStack-shaped）

```md
| UI / 系统意图 | key | kind | fn → op | enabled | stale / refetch | onSuccess | UI SoT |
|---------------|-----|------|---------|---------|-----------------|-----------|--------|
| PDP 首屏 HTML | ["product", id] + stock | loader-join | RSC → pdp.loader | always | — | hydrate initialData | HTML → Query |
| 水合后库存 | ["stock", skuId] | query | → stock.get | mounted | staleTime 15–30s; refetchOnWindowFocus | setQuery | PDP buy box |
| 加购 | ["cart","add"] | mutation | → cart.add | authed or guest token | n/a | setQuery cart; invalidate ["cart"] | Cart badge |
```

### C. Minimal sequence（可选）

```text
/pdp/[id] RSC → parallel product+stock → HTML
hydrate → Query keys seeded
add-to-cart mutation → setQueryData cart + invalidate lists
```

## Invalidation precision

Prefer: mutation response → `setQueryData` for known entities; invalidate list
keys that may include them; avoid `invalidateQueries()` with no filter.

## BFF vs traffic gateway vs RSC join

| | API gateway | RSC / loader join | BFF (per UI family) |
|--|-------------|-------------------|---------------------|
| Job | Authn edge, rate limit, routing | First-paint parallel compose in the web app | Aggregate/trim/adapt for one client family |
| Anti-pattern | Stuffing screen DTOs into a dumb proxy | Becoming a second domain brain | Copying pricing/eligibility per client |

## List-load ladder

| Pattern | Prefer when | Watch |
|---------|-------------|-------|
| Cursor / page links | Shareable position, SEO, admin tables | Page size vs INP |
| Load-more | Explicit control; simpler a11y | Extra click friction |
| Infinite / feed | Continuous skim engagement | CLS, footer shove, SEO; pair with reserved skeleton + optional virtualize |
| Prefetch next page | Sentinel approaches (`rootMargin`) | Wasted bandwidth if bounce rate high |

Infinite does **not** replace pagination of the **API**; it only changes when
the next page is requested. Growing DOM still needs `cn-fe-rendering-perf`.

## Interview drills

| Prompt | Design answer |
|--------|----------------|
| How avoid race on search? | Key by term; abort/ignore outdated; debounce input |
| Parallel vs waterfall? | Dependency graph; only sequence true edges |
| Optimistic update risks? | Rollback + disable conflicts; only when UX budget needs it |
| Infinite vs virtualize? | Infinite = fetch cadence; virtualize = DOM window — often both |
| Show me the API layer | Catalog + interaction map (keys / invalidate) — not “we use Query” |

## EVAL-ONLY

Listing every TanStack option name without a critical-path graph or catalog.
