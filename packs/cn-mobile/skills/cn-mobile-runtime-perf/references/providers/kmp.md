# cn-mobile-runtime-perf — provider: kmp

Kotlin Multiplatform / Compose Multiplatform. Shared code can **hurt or help**
cold start on **both** hosts — UI frame and process budgets stay **per platform**.

## Cold-start map（KMP-specific）

| Phase | Meaning | Typical killers |
|-------|---------|-----------------|
| Shared bootstrap | Koin/manual graph, serializers, SQLDelight open | Sync shared init on platform main |
| Platform process | Android Application / iOS app launch | Same provider/dyld taxes as native |
| UI host first frame | Android View/Compose, iOS UIKit/SwiftUI, or **CMP** | Assuming CMP startup == Android Compose |
| Interactive | Shared use-cases + platform UI | Shared “load everything” before first paint |

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Stage TTID work | Platform entry starts UI ASAP; shared init in phases |
| Defer non-critical init | Shared “phase 2” after first frame; feature modules lazy |
| Collapse init tax | Android host: App Startup; iOS: thin didFinishLaunching |
| Shell-first | Shared disk cache policy; platform paints shell |
| Off UI thread | `Dispatchers.Default` / IO in shared; **never** block main from shared |
| Virtualize lists | Platform lists (RecyclerView / LazyColumn / UITableView) or CMP lists — budget per target |
| Shrink binary | Audit shared module size; don't pull UI toolkits into shared |
| Image decode | Platform pipelines; shared holds URLs/metadata only |
| Prefetch | Shared policy objects; platform executors |

## Boundary

| Share | Keep platform |
|-------|---------------|
| Parse/merge/domain CPU; init **policy** | Process taxes, list virtualization, GPU, splash |
| Budget numbers (TTID/TTFD) | Profilers (Android Studio / Instruments / CMP target) |

## Measure

| Do | Don't |
|----|-------|
| Cold start **per UI target** (Android app, iOS app, CMP) | One “KMP startup” number for all hosts |
| Profile shared init on main-thread samples | Hide sync SQLDelight/open in shared `init` |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android host | Provider tax + ART profiles | App Startup; Baseline Profile on Android app |
| iOS host | dyld + main-thread UIKit/SwiftUI | Thin bridge; shared off main |
| KMP-only UI share myth | Shared domain ≠ shared frame budget | Measure each UI stack |
| Compose Multiplatform | CMP list/startup ≠ pure Android Compose | Budget per target; don't assume parity |
| Hybrid | WKWebView vs Android WebView cold open | Platform hosts; shared only open-budget policy |

## Fork reminder

Strip coroutine/dispatcher/CMP names — cold-start and frame levers in `SKILL.md` hold.
Always compose with `android.md` / `ios.md` for host process taxes.
