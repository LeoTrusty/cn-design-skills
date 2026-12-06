# cn-mobile-runtime-perf — provider: ios (native)

Pure UIKit / SwiftUI. Generic first-frame vs interactive ladders still own the
decision; this file maps **iOS-only** levers.

## Cold-start map

| Generic phase | iOS mapping |
|---------------|-------------|
| Process create | dyld load / **pre-main** (+ static initializers) |
| TTID≈ | First frame drawn (Apple launch goal often discussed ~400ms class — team-set) |
| TTFD≈ | Usable UI (content ready); not automatic — define journey |
| Resume vs launch | Activation may be resume (fast) or launch; **prewarming** can skew metrics |

## Options → APIs

| Generic option | iOS mapping |
|----------------|-------------|
| Stage TTID work | Cut pre-main + `application(_:didFinishLaunching:)` sync; avoid heavy `+load` / static init |
| Defer non-critical init | After first frame / first runloop; keep crash reporters early |
| Shell-first UI | Launch storyboard/splash then hydrate; don't block first draw on network |
| Off UI thread | Background queues; never block main before first frame |
| Shrink binary | Dead-strip; asset catalogs; watch dyld time for fat frameworks |
| Virtualize lists | `UICollectionView` / Lazy stacks; cell complexity budget |

## Measure

| Tool | Use for |
|------|---------|
| Instruments — App Launch / Time Profiler | Pre-main vs main-thread before first frame |
| MetricKit / XCTest launch measures | Field / lab trends |
| Prewarm-aware instrumentation | Don't treat prewarmed process as cold without labeling |

## 平台特有压力

| Pressure | Design lever |
|----------|--------------|
| Watchdog kill on too-slow launch | Keep didFinishLaunching thin |
| Static initializers from frameworks | Audit linked libs; prefer lazy |
| Prewarming | Document cold vs prewarm in dashboards (esp. RN hosts) |
| Main-thread layout before first draw | Defer non-essential UI work |

## Fork reminder

Strip dyld / Instruments names — first-frame vs interactive gates in `SKILL.md` remain.
When the UI is RN/Flutter hosted on iOS, also read `rn.md` / `flutter.md`.
