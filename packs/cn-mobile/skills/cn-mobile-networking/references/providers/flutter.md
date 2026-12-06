# cn-mobile-networking — provider: flutter

`dio` / `http` + CancelToken; connectivity via `connectivity_plus`.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| On-demand fetch | `dio`/`http` in repository |
| Prefetch on intent | Warm repository before route |
| Parallel / sequential | `Future.wait` vs chained Futures |
| Timeout + retry + backoff | `dio` connect/receive timeout + interceptor retry cap |
| Idempotent write + request id | Interceptor / body field |
| Pagination / cursor | Page in request; repository merges |
| Cancel in-flight | `CancelToken` on dispose / key change |
| Connectivity-aware | `connectivity_plus` gate |
| Client API facade | Repository / remote data source; widgets never own Dio URLs |
| BFF / screen aggregation | Repository calls shaped edge DTO; no pricing in client |

## Notes

| Concern | Prefer |
|---------|--------|
| Client shape | One `dio`/`http` instance + auth/redaction interceptors |
| Offline | Gate with `connectivity_plus`; durable writes → offline-sync |
| Pinning | HttpOverrides/adapters only with backup pins + rollout |
| H5 + native | Hybrid pages reuse BFF; bridge is not a second API layer |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | Isolates + platform channels under radio loss | CancelToken on route pop; don't retry forever |
| iOS | App Refresh limits; ATS | Bounded timeout; BFF to collapse waterfalls |
| WebView island | Gesture + channel chatter during scroll | Prefetch/BFF before opening hybrid |
| CMP / multi-window | Shared client ≠ shared connectivity APIs | expect connectivity; one retry policy |

## Fork reminder

Strip dio/CancelToken — timeout/cancel/retry/BFF options in `SKILL.md` still decide.
