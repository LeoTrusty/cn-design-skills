# Networking — deep dive

## Client API interaction layer（接口交互层）

Designs with any remote IO must name this surface even when **BFF = skip**.

| Concern | Owns | Does not own |
|---------|------|--------------|
| URL / method / headers / wire JSON | API facade / repository remote source | Screens, client-store |
| DTO ↔ domain / cache model map | Facade (or adjacent mapper) | UI widgets |
| Typed transport errors (incl. 200+error body) | Facade → `cn-mobile-error-ux` | Ad-hoc string toasts |
| Retry / cancel / timeout policy | This skill (choreography knobs) | Per-screen copy-paste |
| Cache identity / staleTime | `cn-mobile-remote-state` | Facade as second cache |
| Durable outbox | `cn-mobile-offline-sync` | Fire-and-forget POST from UI |

**Default recipe:** UI / presentation observes remote-state **or** local warehouse →
facade performs IO → map wire → upsert cache / merge local. Mutations that must
survive kill go through outbox, not a second “UI POST path”.

**Cache shape hint:**

| Edge contract | Prefer remote-state option |
|---------------|----------------------------|
| Screen-shaped BFF DTO | Document / screen cache |
| Entity / resource APIs | Normalized remote cache |

## Output templates（设计稿直接贴）

### A. Edge API catalog

```md
| op id | Method + path | kind | request (wire) | response (wire) | auth | notes |
|-------|---------------|------|----------------|-----------------|------|-------|
| notes.sync | POST /v1/notes/sync | sync-batch | { cursor, pushes[] } | { cursor, pulls[], acks[], conflicts[] } | bearer | 1 RTT push+pull |
| session.me | GET /v1/me | query | — | { userId, displayName } | bearer | remote-state |
```

- BFF **on**：path 写 BFF 表面（如 `GET /mobile/bff/home`），notes 写聚合了哪些 domain。
- BFF **skip**：path 写 Direct domain；仍要完整列表。

### B. Interaction map（TanStack-shaped）

```md
| UI / 系统意图 | key | kind | fn → op | enabled | stale / refetch | onSuccess | UI SoT |
|---------------|-----|------|---------|---------|-----------------|-----------|--------|
| 列表首屏 | — | local-read | — | always | — | — | NotesDB |
| 连通后同步 | ["notes","sync"] | mutation | NotesSyncApi.sync → notes.sync | online && authed && outbox>0 | n/a；resume/reconnect 触发 | acks→outbox；pulls merge NotesDB；cursor setQuery | outbox + NotesDB |
| 账号资料 | ["session","me"] | query | → session.me | authed | staleTime 5m；refetchOnResume | set remote-state | Account island |
```

**Offline-first 易错点：** 把「列表」写成远程 `query notes.list`——若 SoT 是本地库，交互表必须标 `local-read`，远程只有 sync/session 等边。

### C. Minimal sequence（可选，复杂旅程）

```text
Editor save → enqueue outbox (no HTTP)
resume + online → mutation ["notes","sync"]
  → POST /v1/notes/sync
  → invalidate/merge local; pending→confirmed chips
```

## BFF vs traffic gateway

| | API gateway (perimeter) | BFF (per UI family) |
|--|-------------------------|---------------------|
| Job | Authn edge, rate limit, routing, TLS terminate | Aggregate, trim, adapt protocol/shape for one client family |
| Audience | All callers | One UI family (e.g. mobile app) |
| Anti-pattern | Stuffing screen DTOs into a dumb proxy | Copying pricing/eligibility into every BFF |

Often **both** exist: gateway in front, BFF behind (or as a shaped route group).

## Per-client-family BFF

When mobile affordances diverge (bytes, fields, journeys), prefer a **mobile BFF**
(or mobile route group) rather than one general-purpose API that over-fetches.
Trigger: critical-path RTT / payload misses `cn-mobile-ux-budget`, or client-side
join of ≥3 domain calls on one screen.

Authority for domain rules stays in domain services — BFF shapes and joins only
(same for H5 via `cn-mobile-hybrid-webview`).

## Retry policy sketch

| Call type | Retry | Requires |
|-----------|-------|----------|
| Idempotent read | Yes, bounded | Backoff + jitter |
| Non-idempotent write | Only with request id | Server dedupe |
| Upload large | Resume / durable queue | `cn-mobile-offline-sync` |

## Sources (distill)

- Sam Newman — [Backends For Frontends](https://samnewman.io/patterns/architectural/bff/) (pattern authority: per-UI edge, not one mega API)
- Industry notes (interview/blog = raw material): per-family shape, gateway≠BFF, aggregate+trim — validated against Newman + existing FE mirror `cn-fe-data-fetching`
