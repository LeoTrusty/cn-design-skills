# cn-mobile-runtime-perf — provider: flutter

Flutter. Generic first-frame vs interactive ladders apply; Flutter’s cold path is
**engine + first frame + data**, measured only in **profile/release (AOT)**.

## Cold-start map（Flutter-specific）

| Phase | Meaning | Typical killers |
|-------|---------|-----------------|
| Process + engine | Native process; Flutter engine start | Fat plugins; sync work in `main()` before `runApp` |
| First frame | First Flutter frame attached | Heavy first build; blocking init; debug/JIT (invalid lab) |
| Interactive | Critical journey usable | Network gate; plugin init still on critical path |
| Optional download | Deferred component fetch (Android/web) | Large features bundled into base APK |

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Colocate state | Local `StatefulWidget` / scoped providers; avoid rebuilding ancestors |
| Stage TTID / first frame | Keep `main()` thin; `runApp` ASAP; no sync Firebase/DB migrate before first frame |
| Defer non-critical init | `WidgetsBinding.instance.addPostFrameCallback` / later; crash libs early |
| Shell-first | Splash + local/disk shell; async hydrate |
| Shrink / defer modules | **Deferred components** (Android + web) for optional features; tree-shake icons; asset audit |
| Off UI isolate | `compute` / Isolates for JSON/encode — not for tiny work |
| Cut channel chatter | Batch `MethodChannel`; avoid per-scroll platform calls |
| Virtualize lists | `ListView.builder` / `SliverList`; `itemExtent` when uniform |
| Image decode budget | `cacheWidth` / `cacheHeight`; sized decode |
| Runtime jank (related) | Impeller reduces shader-compile jank (more frame than cold; still profile) |

## Measure

| Do | Don't |
|----|-------|
| **Profile** or release on physical device | Trust **debug/JIT** cold-start numbers |
| Timeline around plugin init + first frame | Only look at “feels fine” on flagship |
| DevTools Performance overlay for frames | Confuse web initialization docs with mobile cold start |

## Tooling

| Concern | Prefer |
|---------|--------|
| Jank proof | Flutter DevTools Performance / Timeline |
| Rebuild noise | Rebuild highlighter; `const` constructors |
| Startup | Timeline events from `main` → first frame → data |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | Play feature modules / deferred components; Skia/Impeller path | Split optional features; profile Android mid-tier |
| iOS | Engine + plugin registration cost | Thin startup; audit plugins |
| Platform views | Nested WebView/Map vs Flutter scroll | Prefer destination WV when janky (`hybrid-webview`) |
| Isolates | Large JSON on UI isolate | `compute` for large payloads |

## Fork reminder

Strip ListView/Isolate/deferred-component/Impeller names — frame/cold-start levers in `SKILL.md` remain.
Android/iOS host concerns → also `android.md` / `ios.md`.
