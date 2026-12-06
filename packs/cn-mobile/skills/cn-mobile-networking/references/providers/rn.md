# cn-mobile-networking — provider: rn

RN transport mapping. Cache/freshness stays in `cn-mobile-remote-state`.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| On-demand fetch | `fetch` / axios inside Query/SWR fn |
| Prefetch on intent | Query `prefetchQuery` on press-in / nav intent |
| Parallel / sequential | `Promise.all` vs dependent keys |
| Timeout + retry + backoff | axios timeout / Abort + capped retry |
| Idempotent write + request id | Header/body id; server honors |
| Pagination / cursor | Page params in Query key |
| Cancel in-flight | `AbortController` on key change / unmount |
| Connectivity-aware | `@react-native-community/netinfo` pause/resume |

## Notes

| Concern | Prefer |
|---------|--------|
| Auth headers | Interceptor; tokens from secure storage |
| TLS pinning | Dedicated libs only with rotation plan (`cn-mobile-security`) |
| Doomed calls offline | Check NetInfo before fan-out; queue writes via offline-sync |

## Fork reminder

Strip fetch/axios/NetInfo — timeout/cancel/retry options in `SKILL.md` remain.
