---
name: cn-fe-rendering-perf
description: >
  This skill should be used when the user asks about rendering performance,
  virtualization, memoization, re-renders, TTI, INP, bundle split, React.memo,
  janky scrolling lists, Intersection Observer / viewport mount, content-visibility,
  scroll FPS, compositor animations, or will-change. Improve render/runtime
  performance from budgets — forces first, library APIs second. Use it whenever
  this concern is active, even if they do not name `cn-fe-rendering-perf`.
---

# Rendering performance

Meet interaction and load budgets by reducing **work that users feel**: long
tasks, oversized DOM, unnecessary subtree renders, and overweight JS.

**Forces first, library APIs second.** Measure → find the bottleneck class →
apply the cheapest fix. Memoization is not a personality.

Budgets & CWV targets → `cn-fe-ux-budget`. State placement that causes render
fan-out → often fix in `cn-fe-client-state` before memo.

## When to reach for this

- Janky typing/scroll; high INP/TBT; large lists; heavy charts.
- Debating `memo` / `useMemo` / virtualization / code-split.
- Profiler shows wide commits or ranked expensive components.

## When NOT to

- No budget or measurement shows a problem (YAGNI) — don't wallpaper `useMemo`.
- The pain is network freshness — `cn-fe-data-fetching` / `cn-fe-server-state`.
- Only first-byte/TTFB — that is backend/CDN, not this block's center.

## Clarify first

- **Which budget fails?** Load (LCP/bundle) vs interaction (INP) vs scroll FPS?
- **Measured cause?** Commit time, layout/paint, JS parse, network?
- **List length / row cost?** DOM nodes? per-row widgets?
- **Update frequency?** Keystrokes at the top of the tree?
- **Off-screen work?** Below-fold islands still mounting/fetching/painting?
- **Cheapest lever?** Move state down before memoizing the world.

## The options

| Option | Use when |
|--------|----------|
| **Fix ownership / colocate state** (default first) | High tree re-renders from state living too high |
| **Split work / defer non-urgent** | Typing must stay snappy; heavy filter can lag |
| **Yield so paint can happen** | Event handlers do visual update first; defer secondary work |
| **Memoize expensive pure work/subtrees** | Profiler proves repeat cost with stable inputs |
| **Virtualize / window lists** | Thousands of rows; DOM/layout is the bottleneck |
| **`content-visibility` (render skip)** | Large off-screen **already-mounted** sections; skip style/layout/paint |
| **Viewport-triggered mount (IO)** | Need JS/network at visibility — lazy island, embed, analytics |
| **Code-split routes & heavy widgets** | Bundle/parse blocks LCP/TTI; route-level islands |
| **Simplify row/UI** | Rows too rich; virtualization alone not enough |
| **Compositor-safe motion** | Animations must stay smooth under scroll/INP pressure |
| **Prioritize LCP media / cut critical JS** | Load budget miss; hero image or fonts on critical path |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Colocate state | Removes whole classes of re-renders | More props plumbing sometimes | Still hot after move → memo/defer |
| Defer non-urgent | Keeps input responsive (INP) | Stale intermediate UI | Work is actually urgent for correctness |
| Yield for paint | Shortens processing+presentation delay | Extra scheduling complexity | Handler already <~few ms |
| Memoize | Skips repeat expensive work | Compare cost; stale-deps bugs; noise | Cheap calc (e.g. `a+b`); no measured win |
| Virtualize | Caps DOM size; scroll stays smooth | A11y/focus/find-in-page complexity | List small OR server pagination already bounds DOM |
| content-visibility | Cheap skip of off-screen render work | Need `contain-intrinsic-size`; DOM APIs can force render | Need to **not fetch/mount** → IO mount; need tiny DOM → virtualize |
| Viewport mount (IO) | Defers JS/network until near viewport | Blank until mount; CLS if no reserved size | Content already in DOM and only paint is hot → content-visibility |
| Code-split | Smaller initial JS | Extra round-trips; spinners | Chunk too small or critical for LCP |
| Simplify row | Less work per frame | Less density/features | Product forbids simplification |
| Compositor-safe motion | Smooth frames without layout/paint | Limited to transform/opacity vocabulary | Must animate layout → FLIP or accept cost |
| LCP media priority | Earlier hero paint | Wrong priority starves other resources | LCP element not an image/font → other levers |

## Behavior under stress

- **Memo theater:** wrap everything; props are new objects each time → no wins,
  more overhead. *Mitigate:* fix identities or drop memo; profile before/after.
- **Virtualize-without-fetch-budget:** 1M rows over the wire then window DOM —
  network/JSON/memory still kill you. *Mitigate:* paginate/cursor first
  (`cn-fe-data-fetching`), then virtualize remaining DOM.
- **Virtualization footguns:** lost focus, broken find-in-page, wrong keys;
  a11y `aria-posinset` set to DOM window index. *Mitigate:* stable ids; data-index
  posinset/setsize; in-app search; modest overscan.
- **Visibility ladder confusion:** `content-visibility` still downloads;
  IO still paints once mounted; virtualize still fetches unless paginated.
  *Mitigate:* pick by bottleneck class (network vs mount vs paint vs DOM count).
- **IO for scroll animation:** IntersectionObserver is idle/async — not for
  parallax/scrub. *Mitigate:* CSS scroll-driven / compositor props, or don't.
- **content-visibility CLS/scrollbar jump:** size containment → 0 height until near.
  *Mitigate:* `contain-intrinsic-size` matching real block size.
- **will-change layer bomb:** promote every card → GPU memory thrash.
  *Mitigate:* promote few measured elements; demote after; honor
  `prefers-reduced-motion: reduce`.
- **Lazy LCP image:** `loading="lazy"` / JS-hidden `src` delays LCP discovery.
  *Mitigate:* LCP in initial HTML; `fetchpriority="high"`; never lazy the LCP.
- **INP long task:** input delay (startup JS) + fat handlers + presentation
  (huge DOM / layout thrash). *Mitigate:* yield after visual update; avoid
  forced sync layout; shrink DOM; keep third-parties off critical path
  (`cn-fe-ux-budget` facades).
- **Hydration / bundle cliff:** huge JS before interactive.
  *Mitigate:* route split; defer below-fold; audit deps.
- **CSR-only public PDP:** crawlers see empty shell; LCP waits on JS.
  *Mitigate:* SSR/SSG for indexable routes (`cn-fe-server-state` + routing).

**Monitor:** Profiler commit times, INP/TBT, FPS while scrolling, DOM node count,
JS bundle bytes on critical route, CLS if placeholders wrong, LCP resource
discovery delay, layer count under motion.

## How to apply

1. Read budgets from `cn-fe-ux-budget` (or set them).
2. Measure (Profiler / Performance / field CWV) — name the bottleneck class.
3. Try colocation / fewer subscribers before memo.
4. Off-screen? Choose visibility ladder: fetch less → IO mount → content-visibility
   → virtualize (see deep-dive).
5. Apply one option from the table; re-measure.
6. Motion: stick to compositor props; gate decorative motion with reduced-motion.
7. Platform → `references/providers/<platform>.md`.
8. Decision table with **measured** triggers in "Change it when".

## Dos and don'ts

**Do**
- Measure first; optimize the ranked offender.
- Prefer architectural fixes (state down, split lists, smaller rows).
- Virtualize when DOM/layout cost dominates, not "because 50 items".
- Keep list keys stable and unique; reserve size for deferred mounts.
- Keep LCP media discoverable in HTML; lazy only below-fold non-LCP.

**Don't**
- Don't default to `useMemo`/`useCallback` on every function.
- Don't virtualize tiny lists.
- Don't chase render count to zero — chase user-facing latency.
- Don't confuse network slowness with render slowness.
- Don't use IntersectionObserver for scroll-scrub animations.
- Don't blanket `will-change` / `translateZ(0)` on every card.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| INP / TBT / interaction p75 | Interaction path urgency |
| LCP / JS KB on route | Code-split / media priority pressure |
| Visible rows × row complexity | Virtualize threshold |
| Off-screen DOM / section count | content-visibility vs IO mount |
| Commit ms of top component | Memo/split candidate |
| State update fan-out (components) | Colocation pressure |
| Scroll FPS | DOM/layout vs JS |
| LCP resource discovery delay | HTML vs JS/CSS discovery |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-fe-ux-budget` — *sets* the numbers this skill must meet
- `cn-fe-client-state` — *often fixes* fan-out without memo
- `cn-fe-view-composition` — *shapes* islands that can code-split
- `cn-fe-data-fetching` — *reduces* work by fetching less
- `cn-mobile-runtime-perf` — *mirrors* (mobile cold start / bridge extras)

## References

- `references/providers/generic.md`
- `references/providers/react.md`
- `references/deep-dive.md`
- [web.dev — Web Vitals](https://web.dev/articles/vitals) (LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 at p75)
- [web.dev — content-visibility](https://web.dev/articles/content-visibility)
- [web.dev — IntersectionObserver](https://web.dev/articles/intersectionobserver)
- [web.dev — Compositor-only properties](https://web.dev/articles/stick-to-compositor-only-properties-and-manage-layer-count)
- [web.dev — prefers-reduced-motion](https://web.dev/articles/prefers-reduced-motion)
