---
name: cn-fe-data-fetching
description: >
  This skill should be used when the user asks about data fetching, API clients,
  the client API / facade interaction layer, DTO mapping, invalidation, suspense
  fetching, parallel requests, request deduplication, race conditions, pagination,
  infinite scroll, BFF / screen aggregation, or HTTP choreography. Pick the
  client↔edge contract and transport patterns for UI data. Use it whenever this
  concern is active, even if they do not name `cn-fe-data-fetching`.
---

# Data fetching

Choose **how** the UI talks to remote edges: the **client API interaction
layer** (who may call HTTP, wire↔domain map, typed errors) and the **transport
choreography** (dedupe, race, retry, paginate, BFF shaping, invalidate).
Ownership and freshness policy live in `cn-fe-server-state`.

Mirrors `cn-mobile-networking` (web deltas: SSR/RSC, focus refetch, Suspense).

## When to reach for this

- Designing the **接口交互层** — API client / facade between UI and wire.
- Parallel vs sequential loads; waterfalls; prefetch on intent.
- Invalidation maps after mutations; optimistic vs pessimistic UI.
- **BFF / screen aggregation** when the client would fan out many domain APIs.
- Pagination / infinite query; abort/race when inputs change.
- Suspense vs explicit loading flags for fetch boundaries.

## When NOT to

- Deciding whether data is client vs server owned — `cn-fe-server-state`.
- Pure render/virtualization of an already-loaded list — `cn-fe-rendering-perf`.
- Pricing / eligibility / authz rules — stay in domain services (not BFF, not UI).
- No network IO in the design (YAGNI).

## Clarify first

- **API facade owner** — which module may construct URLs / headers / wire JSON?
- **Wire vs domain** — where do DTO ↔ cache/domain models map?
- **Critical path** — which fetches block first paint / first interaction?
- **Round-trips** — would a BFF (or server parallel join) collapse a waterfall?
- **Client family** — does web need a different shape than mobile/H5?
- **Edge kind** — traffic gateway already present? (≠ BFF adapt layer)
- **Concurrency** — independent resources? dependent (id from A needed for B)?
- **Input volatility** — search-as-you-type? route param thrash?
- **Mutation blast radius** — which queries must refresh after a write?
- **Failure budget** — retries ok? idempotent? show partial UI?

## The options

| Option | Use when |
|--------|----------|
| **Client API facade** (default if any remote IO) | One place for wire DTO map, auth attach, typed errors; views must not own HTTP |
| **On-demand fetch** (default choreography) | Observer mounts / key changes; simplest |
| **Prefetch on intent** | Hover/focus/route likely; hide latency |
| **Parallel fan-out** | Independent resources on same screen |
| **Sequential / dependent** | Later key needs earlier result |
| **Suspense boundary fetch** | Want declarative loading boundaries |
| **Direct domain APIs** | Screen is already 1–2 stable resources; RTT fits budget |
| **Server parallel join** (RSC/loader) | First paint needs multi-resource HTML without a dedicated BFF service |
| **BFF / screen aggregation** (per client family) | Waterfall / over-fetch; need shaped DTO + edge auth beyond one server render |
| **Shared general API** | All UIs truly need the same shape (rare once clients diverge) |
| **Pagination / cursor** (prefer for large sets) | Need stable URLs, SEO, shareable position, bounded payload |
| **Load-more button** | Explicit user control; better than auto-infinite for many admin UIs |
| **Infinite / feed append** | Engagement feed; next page via sentinel near viewport |
| **Polling / live** | Freshness cannot wait for focus/mutation |
| **Idempotent mutation + conflict policy** | Writes that may retry or collide (double-submit, stale edit) |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| API facade | Single map/error/auth surface; testable | Indirection | Zero remote IO → YAGNI |
| On-demand | Simple; no wasted calls | Waterfalls; empty first paint | Intent is predictable → prefetch |
| Prefetch | Snappy navigation | Extra load / wrong guesses | Prefetch hit rate low or costs spike |
| Parallel | Minimal wait for independent data | More simultaneous pressure on API | API concurrency limits / rate limits |
| Sequential | Correct dependent keys | Latency sum; waterfall | Backend can join / BFF can batch |
| Suspense | Cleaner loading trees | Boundary placement skill; error bubbles | Need fine-grained partial paint without boundary redesign |
| Direct domain APIs | No extra hop/ops | Client joins; fat payloads | Radio/TTI budget miss / shape diverge → BFF or server join |
| Server parallel join | One HTML RTT for first paint | Couples render to many backends | Many clients need same shape → extract BFF; or single call already |
| BFF (per family) | One RTT; client-shaped DTO; edge auth | Extra hop/ops; god-BFF temptation | Screen already 1 call & same shape → skip |
| Shared general API | One contract | Over-fetch / client glue | Client affordances diverge → per-family BFF |
| Pagination / cursor | Bounded work & payload; shareable page | More clicks; key design | Users need continuous skim → load-more/infinite |
| Load-more | Clear control; easier a11y than infinite | Friction vs auto-append | Feed UX demands continuous scroll |
| Infinite / feed | Low friction skim | Footer/CLS; SEO/deep-link hard; a11y contract | Need stable URL/position → paginate; DOM grows → virtualize (`cn-fe-rendering-perf`) |
| Polling | Keeps hot views fresh | Battery/API cost; thrash | Prefer push or invalidate-on-event |
| Idempotent mutation | Safe retry; clearer conflict handling | Needs idempotency keys / version fields | Read-only screens |

## Behavior under stress

- **Race / out-of-order:** fast typing shows stale response for older query.
  *Mitigate:* key by input; ignore/abort outdated; takeLatest semantics.
- **Retry storms:** failing endpoint × default retries × many observers.
  *Mitigate:* bounded retry; circuit; don't retry 4xx; jitter.
- **Invalidation fan-out:** one write refetches the world.
  *Mitigate:* precise keys; targeted invalidate; patch cache from mutation result.
- **Waterfall amplify:** layout waits for user waits for list waits for details.
  *Mitigate:* parallelize independents; BFF / server join; defer secondary panels.
- **Budget theater with BFF=skip:** SEO/first-paint path still fans out unsjoined
  domain GETs (client or sequential loaders) while the doc claims LCP/API p95 pass.
  *Mitigate:* loader-join / screen aggregate that matches Quantify RTT; or raise
  the budget honestly — do not treat "skip" as free.
- **No API facade:** components paste URLs / parse wire JSON / attach tokens.
  *Mitigate:* one facade; UI observes `cn-fe-server-state`, not raw `fetch`.
- **Wire DTO leaked into UI/store:** rename fields break half the app.
  *Mitigate:* map at facade; cache domain/normalized models (`server-state`).
- **Duplicate in-flight:** same key fetched N times from N mounts.
  *Mitigate:* dedupe by identity (server-state cache observers).
- **Infinite CLS / footer shove:** next page paints without reserved space or
  pushes a sticky footer. *Mitigate:* skeleton geometry; avoid footer under feed;
  prefetch next page with IO `rootMargin` ahead of sentinel
  (`cn-fe-error-ux` + `cn-fe-rendering-perf`).
- **Infinite without virtualize:** DOM grows forever → scroll/INP collapse.
  *Mitigate:* window rendered rows; still paginate fetch (`cn-fe-rendering-perf`).
- **BFF god-service:** eligibility/pricing copied into BFF per client.
  *Mitigate:* aggregate + shape only; domain services remain authority.
- **Gateway confused with BFF:** traffic ACL/rate-limit mistaken for screen shape.
  *Mitigate:* gateway = perimeter; BFF = per-UI adapt (often both).
- **Non-idempotent retry:** double charge / double create on flaky networks.
  *Mitigate:* idempotency key; optimistic UI only with rollback (`cn-fe-error-ux`).
- **Stale write conflict:** two tabs overwrite without version check.
  *Mitigate:* ETag/version; surface conflict UX; refetch-before-overwrite.

**Monitor:** in-flight count, duplicate ratio, p95 fetch time, abort rate,
invalidation→refetch count per mutation, error composition (4xx vs 5xx).

## Required design output（远程 IO 必出；BFF=skip 也必出）

散文勾选「有个 facade / 用 TanStack」不算完成。必须落两张表（模板见 `references/deep-dive.md`）：

### A. Edge API catalog（接口列表）

客户端 / 服务端渲染**实际会打到的边**上的每一个 op（BFF 表面、RSC loader 调的 domain、或 Direct）：

| op id | Method + path | kind | request (wire) | response (wire) | auth | notes |
|-------|---------------|------|----------------|-----------------|------|-------|

`kind` ∈ `query` | `mutation` | `loader-join`（服务端并行拼屏时注明聚合了哪些 domain）。  
**不要**只写「以后用 BFF」而不列 path；skip 时 catalog = domain API 列表。

### B. Interaction map（交互表 · TanStack Query 概念）

用 **query / mutation / key / stale / invalidate** 描述「谁在何时打哪个 op」——词汇对齐 TanStack Query，落地不绑库名：

| UI / 系统意图 | key（类 queryKey） | kind | queryFn / mutationFn → op id | enabled | staleTime / refetch | onSuccess（invalidate / set） | UI 实际观察的 SoT |
|---------------|-------------------|------|------------------------------|---------|---------------------|------------------------------|-------------------|

必填规则：

- 每个 catalog op ≥1 行交互；禁止「孤儿接口」。
- SSR/RSC 首屏：写明 hydrate → 哪个 key 的 `initialData`；后续客户端交互另起行。
- Mutation 写清 blast radius：`invalidate` 哪些 key，或 `setQueryData` 补丁。
- 与 `cn-fe-server-state` **共用同一套 key**。

概念对照（Fork：去掉 TanStack 专名后决策仍成立）：

| TanStack 概念 | 本块要求写清的决策 |
|---------------|-------------------|
| `queryKey` / `mutationKey` | 稳定 identity；同资源同 key |
| `queryFn` / `mutationFn` | 只经 API facade；指向 catalog op |
| `staleTime` / refetchOnWindowFocus·Reconnect | 新鲜度窗口与触发 |
| `enabled` | 未登录 / 缺依赖 id 时不打 |
| `invalidateQueries` / `setQueryData` | 写后刷新范围 |
| `retry` / cancel / AbortSignal | 有界重试；key 变更取消 |
| `isPending` / error | → `cn-fe-error-ux` |

## How to apply

1. Clarify；点名 **API facade** 与 wire↔domain map。
2. 列出关键路径 round-trips；选 Direct / **server parallel join** / **per-family BFF**。
   **First-paint / SEO HTML that needs multiple resources:** the pick must **close
   the RTT story** against `cn-fe-ux-budget` (join and/or screen-shaped aggregate).
   **BFF=skip is allowed** when RSC/loader-join (or equivalent) already collapses
   the critical path — skip is **not** a license for a client-side multi-GET
   waterfall on the LCP/SEO route while claiming the budget passes.
3. **先写 Edge API catalog**，再写 **Interaction map**（上节）。
4. Define keys + invalidation map with `cn-fe-server-state` freshness budgets.
5. Add race/abort for volatile inputs; bound retries for idempotent reads.
6. Pick list-load ladder: **cursor/paginate → load-more → infinite**; pair infinite
   with reserved space + optional virtualize (`cn-fe-ux-budget` / `cn-fe-rendering-perf`).
7. Platform → providers；Decision 表。

## Dos and don'ts

**Do**
- Dedupe by resource identity; one in-flight per key.
- Invalidate the smallest sufficient key set after writes.
- Abort or ignore stale responses when the key changed.
- Prefetch only with measurable intent and a hit-rate story.
- Ship **catalog + interaction map** in every remote-IO design.
- Keep one API facade; BFF for shape/aggregate — not domain brain.
- When BFF=skip, still show **loader-join** (or single-op) rows that meet the
  first-paint budget — write the round-trip math next to Quantify.

**Don't**
- Don't `await` independent calls in series without a dependency.
- Don't retry non-idempotent POSTs blindly.
- Don't refetch the entire app cache on every mutation.
- Don't mix ad-hoc `useEffect` fetch soups with a cache library without a policy.
- Don't let views own HTTP or leak wire DTOs into client stores.
- Don't stop at「BFF=skip / RSC 拼一下」without listing ops and query/mutation keys.
- Don't equate API gateway with BFF.
- Don't claim LCP/API p95 pass while the SEO/first-paint path fans out unsjoined
  domain GETs on the client (or an equivalent waterfall).

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Round-trips on critical path | Drive parallelize / BFF / prefetch |
| Key change rate (inputs/s) | Drive debounce + race handling |
| Page size / payload KB | Drive pagination thresholds |
| Retry × observers | Storm risk |
| Prefetch hit rate | Keep or cut prefetch |
| Mutation→refetch count | Precision of invalidation |

## Choosing a provider

Default to generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-fe-server-state` — *owns* freshness & cache identity
- `cn-fe-client-state` — *must not* absorb fetch status as fake global state
- `cn-fe-error-ux` — *owns* loading/error/retry presentation
- `cn-fe-routing` — *triggers* loaders / key params
- `cn-fe-ux-budget` — *sets* latency budgets that force prefetch/BFF

## References

- `references/providers/generic.md`
- `references/providers/react.md`
- `references/deep-dive.md`
- TanStack Query guides: Important Defaults, Invalidations, Paginated/Infinite Queries
