---
name: cn-mobile-runtime-perf
description: >
  This skill should be used when the user asks about mobile performance, cold
  start, jank, FlatList, Flutter rebuilds, package size, bridge cost, or frame
  drops. Improve runtime performance from budgets — forces first, APIs second.
  Use it whenever this concern is active, even if they do not name
  `cn-mobile-runtime-perf`.
---

# Mobile runtime performance

Meet startup and interaction budgets by reducing **work users feel**: long
main-thread tasks, oversized lists, unnecessary rebuilds/bridge traffic, fat
binaries, and decode spikes.

**Forces first, library APIs second.** Measure → name bottleneck class → cheapest
fix. Memoization / `RepaintBoundary` / `React.memo` is not a personality.

Budgets → `cn-mobile-ux-budget`. State fan-out → often fix in
`cn-mobile-client-state` first. Deep theory *mirrors* `cn-fe-rendering-perf`.

## When to reach for this

- Cold start too slow; scroll jank; high rebuild/bridge cost.
- Debating virtualization, deferred init, isolate/worker, binary trim.
- Profiler shows UI-thread stalls or ranked expensive widgets.

## When NOT to

- No budget or measurement (YAGNI) — don't wallpaper memo.
- Pain is freshness/sync — `cn-mobile-remote-state` / `offline-sync` / networking.
- Only product scope — `cn-mobile-requirements-scoping`.

## Clarify first

- **Which budget fails?** Cold start vs frame/scroll vs binary vs memory?
- **Measured cause?** Main-thread sync IO, layout, JS/Dart work, decode, bridge?
- **List length / row cost?**
- **Update frequency?** High-churn state at the top of the tree?
- **Cheapest lever?** Move state down / defer init before micro-optimizing.

## The options

| Option | Use when |
|--------|----------|
| **Fix ownership / colocate state** (default first) | Wide rebuilds from state living too high |
| **Defer non-critical init** | Cold start miss; SDKs/analytics not needed for first interactive |
| **Virtualize / window lists** | Long lists; cell layout dominates |
| **Simplify cells** | Rows too rich; virtualization alone insufficient |
| **Move heavy off UI thread** | Encode/JSON/image/CPU spikes stall frames |
| **Cut bridge / channel chatter** | RN/Flutter platform calls in scroll/hot paths |
| **Shrink binary / assets** | Download/install or memory pressure |
| **Image decode budget** | Large bitmaps; OOM / jank on feeds |
| **Prefetch with care** | Hide latency without wasting radio/battery |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Colocate state | Removes whole classes of rebuilds | More plumbing | Still hot → memo/defer targeted |
| Defer init | Faster first interactive | Feature late-ready; race bugs | Deferred work is on critical journey |
| Virtualize | Caps active cells | Focus/a11y/scroll restore complexity | List already short or server-paginated small |
| Simplify cells | Less work per frame | Less density | Product forbids |
| Off UI thread | Smooth frames | Serialization/complexity | Work already < few ms |
| Cut bridge traffic | Less hop latency/jank | May need native module redesign | Hot path still chatty |
| Shrink binary | Install & memory | Feature flags/split complexity | Size within cap |
| Image budget | Fewer decode stalls/OOM | Quality trade | Hero must be sharp → reserve decode budget |
| Prefetch | Feels instant | Wasted bytes/battery | Low hit rate → stop |

## Behavior under stress

- **Memo theater:** wrap everything; identities change every frame → no wins.
  *Mitigate:* fix identities or drop memo; profile before/after.
- **Virtualize without fetch budget:** huge JSON then window DOM/widgets.
  *Mitigate:* paginate first (`networking`), then virtualize.
- **Cold-start SDK pile-on:** analytics/AB/crash all sync on launch.
  *Mitigate:* defer; stage after first interactive; budget owners.
- **Bridge in scroll:** per-row native calls.
  *Mitigate:* batch; precompute; move work native-side once.
- **Image bomb:** full-res decode for thumbnails.
  *Mitigate:* size-aware decode; disk/memory caps.
- **Resume jank:** foreground refetch + rebuild storm.
  *Mitigate:* coalesce with remote-state staleTime; lifecycle-aware.

**Monitor:** cold→interactive, frame drop rate, scroll FPS, binary Δ, peak RSS,
bridge call rate on hot journeys.

## How to apply

1. Read budgets from `cn-mobile-ux-budget` (or set them).
2. Measure — name bottleneck class (startup / frame / binary / memory).
3. Try colocation / defer init before micro-memo.
4. Apply one option; re-measure on mid-tier device.
5. Platform → provider.
6. Decision table with **measured** triggers.

## Dos and don'ts

**Do**
- Measure on mid-tier; optimize the ranked offender.
- Prefer structural fixes (defer, paginate, simpler cells).
- Keep list keys stable; reserve layout for lazy widgets.

**Don't**
- Don't default to memo on every widget.
- Don't virtualize tiny lists.
- Don't confuse network slowness with render/startup slowness.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Cold → interactive (ms) | Defer init ladder |
| Frame time / drop rate | Virtualize / off-thread / simplify |
| Active cell count / row cost | Virtualize vs simplify |
| Binary size Δ | SDK/asset audit |
| Bridge calls / scroll second | Batch or redesign |
| Image decode megapixels | Resize policy |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-ux-budget` — *sets* gates this skill spends
- `cn-mobile-app-lifecycle` — *shapes* cold/warm/resume work
- `cn-mobile-client-state` — *fixes* rebuild fan-out at source
- `cn-mobile-networking` — *bounds* payload before virtualize
- `cn-mobile-hybrid-webview` — *budgets* cold WV / pool memory
- `cn-mobile-screen-composition` — *defers* heavy islands
- `cn-mobile-observability` — *proves* field perf
- `cn-mobile-navigation` — *affects* transition cost / first frame per destination

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
- Mirror theory: `cn-fe-rendering-perf`
