# Mobile runtime performance — deep dive

## Cold-start phases（决策用，不绑栈）

Optimize assuming **cold** (process must be created). Warm/hot improve as a side effect.

| Phase | Ends when | Typical killers | Lever |
|-------|-----------|-----------------|-------|
| Process create | App object exists | Multi auto-init / provider tax; static init | Collapse init graph |
| Pre-first-frame | **TTID** — first pixel/frame | Sync disk/DB/prefs; heavy Application work; fat splash logic | Stage TTID ladder |
| Post-frame → interactive | **TTFD** — critical journey usable | SDK pile-on; blocking network; empty shell with no cache | Defer; shell-first + disk SWR |
| After interactive | Secondary panels | Prefetch storms; image bomb | Budget secondary work |

**TTID vs TTFD** (Android App quality vocabulary; iOS maps to first frame vs usable UI):

- TTID: user knows “it launched”.
- TTFD: user can act on the critical journey.
- Both red → users leave; celebrating only TTID is a false win.
- Field/lab: signal “fully drawn” only when critical UI is usable (too early collapses TTID≈TTFD).

## TTID / TTFD init ladders

**TTID ladder (before first frame) — keep minimal:**

1. Process + framework bootstrap  
2. Minimal DI / config needed to construct root UI  
3. Inflate/paint shell (or splash that is not doing real work)  
4. **Stop** — no analytics/AB/push/heavy DB migrate unless paint depends on it  

**TTFD ladder (after first frame, before interactive):**

1. Restore **minimal** local/disk snapshot for critical screen (`remote-state` / offline)  
2. Auth gate if journey requires it  
3. Critical remote fetch (bounded; not the world)  
4. Mark interactive / fully drawn  
5. **Then** deferred SDKs, secondary panels, prefetch  

**Never defer:** crash / ANR reporters needed to see launch crashes (`observability`).

## Cache tiers that affect startup (ownership)

| Tier | Owner skill | Cold-start role |
|------|-------------|-----------------|
| UI chrome / drafts | `client-state` | Tiny; optional saved state |
| Remote memory cache | `remote-state` | Fast revisit; dies with process |
| Remote disk dehydrate | `remote-state` + lifecycle | Shell-first cold path; needs **age** |
| Offline working copy / outbox | `offline-sync` | Not “HTTP cache”; durable truth for writes |
| Image memory / disk | runtime-perf budget + image pipeline | Cap decode + eviction |
| HTTP Cache-Control | networking / CDN | ≠ app query cache policy |

## Per-stack cold-start map（栈不同，杠杆不同）

Generic ladders above stay; **mapping lives in `providers/`**. Do not paste RN Hermes
defaults into Flutter, or Baseline Profiles into iOS-only designs.

| Stack | Extra phases / metrics | Distinct levers | Measure |
|-------|------------------------|-----------------|---------|
| **Native Android** | Process → Application → Activity → TTID → TTFD | App Startup (merge providers); Baseline/Startup Profiles; cut `Application.onCreate` sync; `reportFullyDrawn` | `am start -W` / Perfetto; mid-tier cold |
| **Native iOS** | dyld/pre-main → first frame → usable UI | Cut pre-main + main-thread before first draw; avoid static init surprises; watchdog | Instruments App Launch; distinguish resume vs launch / prewarm |
| **React Native** | Native launch + **bundle load/eval** + **TTR** + **TTI** | Hermes bytecode (default); shrink top-level JS; inline requires / lazy screens; defer SDKs after TTR | Release/Hermes only; Expo-style TTR≠TTI; Android TotalTime often = first frame ≠ TTI |
| **Flutter** | Engine attach + first frame + data ready | AOT **profile/release** only; post-frame SDK init; deferred components (Android/web size); trim `main()` sync | Profile mode + physical device; never trust debug/JIT cold numbers |
| **KMP / CMP** | Shared bootstrap **plus** each UI host cold path | Shared init stages without blocking platform main; CMP list/startup ≠ pure Android Compose | Budget **per target**; shared module size audit |

**Cross-stack rule:** same product budgets (TTID/TTFD) → different owning work. Naming
Hermes or Baseline Profile in a Flutter design without a Flutter lever is a Fork fail.

## Sources (distill)

- Android — [App startup time](https://developer.android.com/topic/performance/issues/launch-time) (TTID/TTFD; cold/warm/hot)
- Android — [App Startup library](https://developer.android.com/topic/libraries/app-startup) / [Baseline Profiles](https://developer.android.com/topic/performance/baselineprofiles/overview)
- Apple — [Reducing your app’s launch time](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time)
- React Native — [Hermes](https://reactnative.dev/docs/hermes) / [Hermes as default](https://reactnative.dev/blog/2022/07/08/hermes-as-the-default)
- Expo — [startup metrics](https://expo.dev/guides/react-native-startup-metrics-explained) (Launch / Bundle / TTR / TTI)
- Flutter — [Deferred components](https://docs.flutter.dev/perf/deferred-components) / [UI performance](https://docs.flutter.dev/perf/ui-performance)
