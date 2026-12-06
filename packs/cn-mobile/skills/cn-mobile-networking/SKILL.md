---
name: cn-mobile-networking
description: >
  This skill should be used when the user asks about mobile networking, API
  clients, the client API / repository interaction layer, DTO mapping, retries,
  timeouts, backoff, request deduplication, pagination on mobile, connectivity
  changes, BFF / screen aggregation for apps, or HTTP choreography. Pick the
  client↔edge contract and transport patterns for app data. Use it whenever this
  concern is active, even if they do not name `cn-mobile-networking`.
---

# Mobile networking

Choose **how** the app talks to remote edges: the **client API interaction
layer** (who may call HTTP, wire↔domain map, typed errors) and the **transport
choreography** (dedupe, race, retry, BFF shaping) over flaky mobile networks.
Persistence, conflict, and offline queues live in `cn-mobile-offline-sync`;
cache ownership / freshness live in `cn-mobile-remote-state`.

Mirrors `cn-fe-data-fetching` with radio / background / connectivity deltas.

## When to reach for this

- Designing the **接口交互层** — API client / repository facade between UI and wire.
- Timeouts, retries, backoff, idempotency for mobile calls.
- Parallel vs sequential loads; waterfalls; prefetch on intent.
- **BFF / screen aggregation** when the client would fan out many domain APIs.
- Pagination / infinite list loading; abort/race when inputs change.
- Connectivity flips (wifi ↔ cellular ↔ offline) mid-flight.
- H5 and native sharing the same aggregation edge (`cn-mobile-hybrid-webview`).

## When NOT to

- Ownership / freshness / cache-as-SoT — `cn-mobile-remote-state`.
- Conflict resolution / durable offline queue — `cn-mobile-offline-sync`.
- Pure render/virtualization of an already-loaded list — `cn-mobile-runtime-perf`.
- Auth token storage / pinning / JSBridge ACL alone — `cn-mobile-security` /
  `cn-mobile-hybrid-webview` (compose).
- Pricing / eligibility / authz rules — stay in domain services (not BFF, not UI).

## Clarify first

- **API facade owner** — which module may construct URLs / headers / wire JSON?
- **Wire vs domain** — where do DTO ↔ cache/domain models map?
- **Critical path** — which fetches block first interactive?
- **Round-trips** — would a BFF collapse a waterfall under the latency budget?
- **Client family** — does mobile need a different shape than web/H5?
- **Edge kind** — traffic gateway already present? (≠ BFF adapt layer)
- **Idempotency** — safe to retry? which methods?
- **Input volatility** — search-as-you-type? rapid screen thrash?
- **Mutation blast radius** — which queries refresh after a write?
- **Background** — must continue when app backgrounds? (`cn-mobile-app-lifecycle`)
- **Failure budget** — show partial UI? queue for later?

## The options

| Option | Use when |
|--------|----------|
| **Client API facade / repository boundary** (default if any remote IO) | Need one place for wire DTO map, auth attach, typed errors; screens must not own HTTP |
| **On-demand fetch** (default choreography) | Observer mounts / key changes; simplest |
| **Prefetch on intent** | Likely navigation; hide latency |
| **Parallel fan-out** | Independent resources on same screen |
| **Sequential / dependent** | Later key needs earlier result |
| **Direct domain APIs** | Screen is already 1–2 stable resources; RTT fits budget |
| **BFF / screen aggregation** (per client family) | Waterfall / over-fetch; mobile needs leaner shape than web; edge auth |
| **Shared general API** | All UIs truly need the same shape (rare once mobile differs) |
| **Timeout + bounded retry + backoff** | Transient mobile failures; cap attempts |
| **Idempotent write + client request id** | Safe retry on POST-like calls |
| **Pagination / cursor** | Large sets; bounded payload |
| **Cancel in-flight on key change** | Avoid races / stale overwrite |
| **Connectivity-aware pause/resume** | Flaky radio; pair with offline queue |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| API facade | Single map/error/auth surface; testable | Indirection | Zero remote IO → YAGNI |
| On-demand | Simple | Waterfalls if nested | Critical path latency → prefetch/parallel/BFF |
| Prefetch | Feels instant | Wasted bytes / battery | Low hit rate → stop |
| Parallel | Latency ↓ | Server/load spikes | Dependent keys → sequential; or BFF join |
| Direct domain APIs | No extra hop/ops | Client joins; fat payloads | Radio budget miss / shape diverge → BFF |
| BFF (per family) | One RTT; client-shaped DTO; lean mobile bytes | Extra hop/ops; god-BFF temptation | Screen already 1 call & same shape → skip |
| Shared general API | One contract | Over-fetch / client glue | Mobile affordances diverge → per-family BFF |
| Retry+backoff | Survives blips | Amplifies outages if unbounded | Cap + jitter; honor Retry-After |
| Idempotent writes | Safe retry | Needs server support | Money moves → require request id |
| Cursor pages | Stable, bounded | More round-trips | Tiny lists → single fetch |
| Cancel on change | No stale races | Complexity | Always for search/typeahead |
| Connectivity-aware | Fewer doomed calls | State machine cost | Offline-first product → sync skill |

## Behavior under stress

- **Retry storms:** amplify partial outages.
  *Mitigate:* max attempts, exponential backoff + jitter, circuit/break budget.
- **Stale response wins race:** wrong UI after fast typing/nav.
  *Mitigate:* cancel or ignore outdated generations.
- **No timeout:** hung spinners forever.
  *Mitigate:* per-call timeouts + user-visible retry (`cn-mobile-error-ux`).
- **Waterfall amplify:** screen waits A→B→C on radio.
  *Mitigate:* parallelize independents; **BFF**; defer secondary panels.
- **No API facade:** screens paste URLs / parse wire JSON / attach tokens.
  *Mitigate:* one facade; UI observes `cn-mobile-remote-state`, not raw clients.
- **Wire DTO leaked into UI/store:** rename fields break half the app.
  *Mitigate:* map at facade; cache domain/normalized models (`remote-state`).
- **BFF god-service:** pricing/eligibility copied into BFF per client.
  *Mitigate:* aggregate + shape only; domain services remain authority
  (same rule for native and H5).
- **Gateway confused with BFF:** traffic ACL/rate-limit mistaken for screen shape.
  *Mitigate:* gateway = perimeter; BFF = per-UI adapt (often both).
- **Background kill mid-upload:** silent data loss.
  *Mitigate:* durable queue (`cn-mobile-offline-sync`) + resume.
- **Large unbounded payloads:** OOM / jank.
  *Mitigate:* pagination; image size policies (`cn-mobile-ux-budget`).

**Monitor:** error rate by endpoint, p95 latency, retry rate, cancel rate,
timeout rate, bytes per journey, critical-path round-trip count.

## Required design output（远程 IO 必出；BFF=skip 也必出）

散文勾选「有个 facade」不算完成。必须落两张表（模板见 `references/deep-dive.md`）：

### A. Edge API catalog（接口列表）

客户端**实际会打到的边**上的每一个 op（BFF 表面 **或** Direct domain；二选一写清）：

| op id | Method + path | kind | request (wire) | response (wire) | auth | notes |
|-------|---------------|------|----------------|-----------------|------|-------|

`kind` ∈ `query` | `mutation` | `sync-batch`（push+pull 一 RTT 时用）。  
**不要**只写「以后用 BFF」而不列 path；skip 时 catalog = domain API 列表。

### B. Interaction map（交互表 · TanStack Query 概念）

用 **query / mutation / key / stale / invalidate** 描述「谁在何时打哪个 op」——词汇对齐 TanStack Query，落地不绑库名：

| UI / 系统意图 | key（类 queryKey） | kind | queryFn / mutationFn → op id | enabled | staleTime / refetch | onSuccess（invalidate / set / merge） | UI 实际观察的 SoT |
|---------------|-------------------|------|------------------------------|---------|---------------------|--------------------------------------|-------------------|

必填规则：

- 每个 catalog op ≥1 行交互；禁止「孤儿接口」。
- 读屏若走 **本地仓库**（offline-first）：交互表写明 `SoT = local`，**不要**假装有远程 `notes.list` query。
- Mutation 写清 blast radius：`invalidate` 哪些 key，或 `setQueryData` / merge 进哪份 cache/本地库。
- 与 `cn-mobile-remote-state` 共用同一套 key 命名；与 outbox 共用时 mutationFn =「flush facade」，不是「Editor 直 POST」。

概念对照（Fork：去掉 TanStack 专名后决策仍成立）：

| TanStack 概念 | 本块要求写清的决策 |
|---------------|-------------------|
| `queryKey` / `mutationKey` | 稳定 identity；同资源同 key |
| `queryFn` / `mutationFn` | 只经 API facade；指向 catalog op |
| `staleTime` / refetchOnFocus·Reconnect | 新鲜度窗口；移动端映射 resume / 连通恢复 |
| `enabled` | 未登录 / 离线 / 无 outbox 时不打 |
| `invalidateQueries` / `setQueryData` | 写后刷新范围；offline 常为 merge 本地库 |
| `retry` / cancel | 有界重试；key 变更取消 |
| `isPending` / error | → `cn-mobile-error-ux`（pending≠confirmed） |

## How to apply

1. Clarify；点名 **API facade** 与 wire↔domain map。
2. 列出关键路径 round-trips；选 Direct vs **per-family BFF**。
3. **先写 Edge API catalog**，再写 **Interaction map**（上节）。
4. 填 timeout/retry/idempotency + typed error envelope。
5. Compose `remote-state`（key / stale）与 offline-sync（若耐久写）。
6. Platform → providers；Decision 表。

## Dos and don'ts

**Do:** Bound retries; cancel races; measure field latency on mid-tier radio;
keep one API facade; prefer BFF for shape/aggregate — not domain brain;
ship catalog + interaction map in every remote-IO design.  
**Don't:** Let screens own HTTP; don't leak wire DTOs into UI stores; don't stuff
business rules into BFF; don't treat HTTP 200 with error body as success without
a contract; don't equate API gateway with BFF; don't stop at「BFF=skip」without
listing the Direct APIs and query/mutation keys.

## Numbers that matter

| Quantity | Why |
|----------|-----|
| Round-trips on critical path | Drive parallelize / BFF / prefetch |
| Timeout ms | Hung UX vs false failure |
| Max retries + backoff | Blip survival vs outage amplify |
| p95 latency / error rate | Budget evidence |
| Payload KB per screen | Radio + parse cost |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-remote-state` — *owns* cache freshness / identity (this block transports)
- `cn-mobile-offline-sync` — *durable* queue / conflicts
- `cn-mobile-client-state` — *UI-owned* chrome; not GET entity dumps
- `cn-mobile-hybrid-webview` — *hosts* H5 that should reuse BFF rules
- `cn-mobile-error-ux` — *user-visible* retry / partial UI
- `cn-mobile-security` — *TLS* / auth headers / pinning
- `cn-mobile-ux-budget` — *latency* budgets
- `cn-mobile-app-lifecycle` — *background* networking limits
- `cn-mobile-scaling-evolution` — *when* BFF becomes a platform concern

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
