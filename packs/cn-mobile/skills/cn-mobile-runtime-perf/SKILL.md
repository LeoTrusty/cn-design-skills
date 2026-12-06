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

- **Which budget fails?** **TTID** vs **TTFD** vs frame/scroll vs binary vs memory?
- **Cold / warm / hot?** Optimize assuming **cold** (Android guidance); warm/hot follow.
- **Measured cause?** Process create, Application/init, main-thread sync IO, layout,
  JS/Dart eval, image decode, bridge?
- **List length / row cost?**
- **Update frequency?** High-churn state at the top of the tree?
- **Cheapest lever?** Move state down / **stage init** before micro-optimizing.

## The options

| Option | Use when |
|--------|----------|
| **Fix ownership / colocate state** (default first) | Wide rebuilds from state living too high |
| **Stage cold-start work (TTID ladder)** | Anything runs before first frame that isn't required to paint |
| **Defer non-critical init (TTFD ladder)** | SDKs/analytics/AB not needed for first interactive |
| **Collapse multi-init / provider tax** | Many auto-init ContentProviders / static initializers inflate process start |
| **Shell-first UI** | Need fast TTID while content still loading (pair disk cache / SWR) |
| **Signal fully drawn** | Field/lab needs TTFD (interactive) distinct from first frame |
| **Virtualize / window lists** | Long lists; cell layout dominates |
| **Simplify cells** | Rows too rich; virtualization alone insufficient |
| **Move heavy off UI thread** | Encode/JSON/image/CPU spikes stall frames |
| **Cut bridge / channel chatter** | RN/Flutter platform calls in scroll/hot paths |
| **Shrink binary / assets / defer modules** | Download/install or parse/eval on cold path |
| **Image decode budget** | Large bitmaps; OOM / jank on feeds |
| **Prefetch with care** | Hide latency without wasting radio/battery |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Colocate state | Removes whole classes of rebuilds | More plumbing | Still hot → memo/defer targeted |
| Stage TTID work | Faster first frame | Requires init inventory | Work truly required to paint |
| Defer to post-TTFD | Faster interactive | Feature late-ready; race bugs | Deferred work is on critical journey |
| Collapse init/providers | Cuts process tax | Init graph discipline | Already single init path |
| Shell-first | Perceived snappy launch | Empty/stale shell risk | Must show live data before interact → tighten |
| Signal fully drawn | Honest TTFD telemetry | Mis-signal if called too early | Call only when critical UI usable |
| Virtualize | Caps active cells | Focus/a11y/scroll restore complexity | List already short or server-paginated small |
| Simplify cells | Less work per frame | Less density | Product forbids |
| Off UI thread | Smooth frames | Serialization/complexity | Work already < few ms |
| Cut bridge traffic | Less hop latency/jank | May need native module redesign | Hot path still chatty |
| Shrink / defer modules | Install & cold eval | Split complexity; late features | Size/eval within cap |
| Image budget | Fewer decode stalls/OOM | Quality trade | Hero must be sharp → reserve decode budget |
| Prefetch | Feels instant | Wasted bytes/battery | Low hit rate → stop |

## Behavior under stress

- **Memo theater:** wrap everything; identities change every frame → no wins.
  *Mitigate:* fix identities or drop memo; profile before/after.
- **Virtualize without fetch budget:** huge JSON then window DOM/widgets.
  *Mitigate:* paginate first (`networking`), then virtualize.
- **TTID/TTFD conflated:** splash “looks fast” but users can't act; or opposite.
  *Mitigate:* separate gates; don't celebrate TTID while TTFD red.
- **Cold-start SDK pile-on:** analytics/AB/push all sync before first frame.
  *Mitigate:* inventory init; stage after TTID; **don't defer crash reporter**
  (crashes before init are invisible — pair `observability`).
- **Provider / static-init tax:** many libraries each auto-start on process create.
  *Mitigate:* single startup graph; lazy components; cut unused auto-init.
- **Main-thread sync IO before paint:** disk/DB/prefs block first frame.
  *Mitigate:* async after shell; or precomputed minimal restore only.
- **Bridge in scroll:** per-row native calls.
  *Mitigate:* batch; precompute; move work native-side once.
- **Image bomb:** full-res decode for thumbnails.
  *Mitigate:* size-aware decode; memory+disk caps (`remote-state` image tier).
- **Resume jank:** foreground refetch + rebuild storm.
  *Mitigate:* coalesce with remote-state staleTime; lifecycle-aware.

**Monitor:** cold **TTID**, cold **TTFD**/first-interactive, warm resume time,
frame drop rate, scroll FPS, binary Δ, peak RSS, bridge call rate on hot journeys.

## How to apply

1. Read budgets from `cn-mobile-ux-budget` — require **TTID and TTFD** numbers.
2. Measure on mid-tier **cold** start; name bottleneck class (pre-frame / post-frame /
   frame / binary / memory).
3. Inventory launch work → **TTID ladder** then **TTFD ladder** (see deep-dive).
4. Try colocation / stage+defer before micro-memo.
5. Apply one option; re-measure; signal fully drawn when TTFD is the gate.
6. Platform → provider.
7. Decision table with **measured** triggers.

## Dos and don'ts

**Do**
- Measure cold start on mid-tier; optimize the ranked offender.
- Separate **first frame** from **first interactive**.
- Prefer structural fixes (stage init, defer, paginate, simpler cells).
- Keep list keys stable; reserve layout for lazy widgets.

**Don't**
- Don't default to memo on every widget.
- Don't virtualize tiny lists.
- Don't confuse network slowness with render/startup slowness.
- Don't treat warm-lab numbers as cold gates.
- Don't call “fully drawn” before the critical journey is usable.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Cold TTID (ms) | Pre-frame sync / provider / paint path |
| Cold TTFD / first interactive (ms) | Defer SDK ladder; shell + cache |
| Frame time / drop rate | Virtualize / off-thread / simplify |
| Active cell count / row cost | Virtualize vs simplify |
| Binary size Δ / JS·Dart eval cost | SDK/asset / defer modules |
| Bridge calls / scroll second | Batch or redesign |
| Image decode megapixels | Resize policy |

## Choosing a provider

Default generic (TTID/TTFD ladders). Named stack → provider — **cold-start levers differ**:

| Named stack | Open |
|-------------|------|
| Pure Android | `references/providers/android.md` |
| Pure iOS | `references/providers/ios.md` |
| React Native | `references/providers/rn.md` (+ host `android`/`ios` as needed) |
| Flutter | `references/providers/flutter.md` (+ host as needed) |
| KMP / CMP | `references/providers/kmp.md` (+ **per-target** host) |

Do not copy Hermes / Baseline Profile / deferred-components into another stack’s design
without that stack’s provider mapping (Fork fail).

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
- `references/providers/android.md`
- `references/providers/ios.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md` (phases + **per-stack map**)
- Mirror theory: `cn-fe-rendering-perf`
