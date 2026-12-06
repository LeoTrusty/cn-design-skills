# cn-mobile-runtime-perf — provider: flutter

Flutter mapping. Prefer `ListView.builder` + `const` before Isolates.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Colocate state | Local `StatefulWidget` / scoped Riverpod; avoid rebuild ancestors |
| Defer non-critical init | Post-frame callbacks; lazy SDK init after first frame |
| Virtualize lists | `ListView.builder` / `SliverList`; fixed `itemExtent` when uniform |
| Simplify cells | Fewer layers; `RepaintBoundary` sparingly after profiling |
| Off UI thread | `compute` / Isolates for JSON/encode/CPU |
| Cut channel chatter | Batch `MethodChannel` / avoid per-scroll platform calls |
| Shrink binary/assets | Tree-shake icons; deferred components where used; asset audit |
| Image decode budget | `cacheWidth`/`cacheHeight`; sized decode |
| Prefetch | Careful `precacheImage` / route intent |

## Tooling

| Concern | Prefer |
|---------|--------|
| Jank proof | Flutter DevTools Performance / Timeline |
| Rebuild noise | DevTools rebuild highlighter; `const` constructors |
| Startup | Timeline events around plugin init |

## Fork reminder

Strip ListView/Isolate/DevTools names — frame/cold-start levers in `SKILL.md` remain.
