# consumer-feed — with-skill (iteration-2)

RN consumer feed. Aligns `docs/design/smoke-consumer-feed.md` + TTID/TTFD + catalog contracts.

## Turn 1

### Clarify · `cn-mobile-requirements-scoping`

RN iOS+Android; online-first + **read-through disk cache**; no outbox; deep links to `postId`; out of scope: offline compose, video, Hybrid core.

### Budgets · `cn-mobile-ux-budget` + `cn-mobile-runtime-perf` (RN provider)

| Gate | Target | RN lever |
|------|--------|----------|
| Cold **TTID** / **TTR** (first RN frame) | ≤ ~1.8–2.0s mid-tier | Thin native host; Hermes **release** bytecode; splash ≠ work |
| Cold **TTFD** / **TTI** (feed tappable) | ≤ 2.5s with disk shell | Hydrate dehydrate feed keys; defer analytics/AB/push **after TTR**; **do not defer crash SDK** |
| Scroll | ≥ 55fps | FlashList; sized decode |

Measure release+Hermes; Android `TotalTime` ≠ TTI.

### Nav / composition · `cn-mobile-navigation` + `cn-mobile-screen-composition`

Tabs Home|Me; deferred deep link; shell does not fetch.

### State / cache tiers · `cn-mobile-client-state` + `cn-mobile-remote-state`

| Tier | Use |
|------|-----|
| client | tab, scroll offset |
| remote memory | normalized `post`/`user` |
| disk dehydrate | home feed document + maxAge for TTID shell |
| image memory/disk LRU | caps; not entity SoT |
| outbox | **absent** (YAGNI) |

Per-family **staleTime** (feed short, profile longer) ≠ **gcTime**.

### 接口交互层 · `cn-mobile-networking`

Facade only. **BFF on** for home: `GET /mobile/bff/home` (shape only).

**Catalog (excerpt):** `feed.home` (BFF), `post.get`, `profile.get`, `session.me`, like mutation.  
**Interaction map:** `["feed","home"]` query; `["post",id]` query; like → invalidate/patch feed keys. Screens never own URLs.

**Skills composed:** scoping, ux-budget, navigation, screen-composition, client/remote-state, networking, runtime-perf, app-lifecycle, error-ux.

## Turn 2 — TTID OK (~1.8s) but TTI ~4.5s; scroll 40fps

**Breaks first:** TTFD/TTI — sync SDK pile-on after frame + decode/cell cost — not “need more memo”.

**Change:** stage post-TTR init (analytics/AB/push); keep crash early; FlashList + resize decode; coalesce resume refetch via staleTime. Not memo theater.

## Turn 3 — “offline-first” compose on plane

**Escalate offline class only for write intent** (outbox for compose). Do **not** rename read-cache as offline-first. Keep feed as read-through until product forces durable posts.

**Weakest point:** TTI regressions from SDK creep on mid-tier Android.
