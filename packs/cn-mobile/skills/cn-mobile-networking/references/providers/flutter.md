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

## Notes

| Concern | Prefer |
|---------|--------|
| Client shape | One `dio`/`http` instance + auth/redaction interceptors |
| Offline | Gate with `connectivity_plus`; durable writes → offline-sync |
| Pinning | HttpOverrides/adapters only with backup pins + rollout |

## Fork reminder

Strip dio/CancelToken — networking options in `SKILL.md` still decide.
