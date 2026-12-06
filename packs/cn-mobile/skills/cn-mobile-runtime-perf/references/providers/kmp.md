# cn-mobile-runtime-perf — provider: kmp

KMP mapping. Shared heavy work; **UI frame budgets still platform**.

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Colocate state | Platform UI; shared holders expose selective flows |
| Defer non-critical init | Shared bootstrap phases; platform entry defers SDKs |
| Virtualize lists | Platform lists (RecyclerView / LazyColumn / UITableView) |
| Simplify cells | Platform cell design; shared models stay thin |
| Off UI thread | Shared dispatchers (`Dispatchers.Default`); never block main |
| Cut channel chatter | Minimize expect/actual chatty bridges on scroll paths |
| Shrink binary | Shared module size audits; avoid pulling UI into shared |
| Image decode | Platform image pipelines; shared only metadata/urls |
| Prefetch | Shared policy; platform executors |

## Boundary

| Share | Keep platform |
|-------|---------------|
| Parse/merge/domain CPU | List virtualization, layout, GPU |
| Budget numbers / policies | Profilers (Android Studio / Instruments) |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | RecyclerView/LazyColumn + shared parse | Shared Default dispatcher; UI stays platform |
| iOS | Main-thread UIKit/SwiftUI | Never block main from shared code |
| KMP-only UI share myth | Shared domain ≠ shared frame budget | Measure each UI stack |
| Compose Multiplatform | CMP list/perf ≠ pure Android Compose | Budget per target; don't assume parity |
| Hybrid | WKWebView vs Android WebView cold open | Platform hosts; shared only open-budget policy |

## Fork reminder

Strip coroutine/dispatcher names — cold-start and frame levers in `SKILL.md` hold.
