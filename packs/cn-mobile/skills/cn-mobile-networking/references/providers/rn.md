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
| Client API facade | Shared `api`/`repository` module; screens observe cache not `fetch` |
| BFF / screen aggregation | Client hits shaped edge; domain rules stay server-side |

## Notes

| Concern | Prefer |
|---------|--------|
| Auth headers | Interceptor; tokens from secure storage |
| TLS pinning | Dedicated libs only with rotation plan (`cn-mobile-security`) |
| Doomed calls offline | Check NetInfo before fan-out; queue writes via offline-sync |
| H5 + native | Same BFF contract when hybrid screens share journeys |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | Doze / OEM radio; OkHttp connection reuse across process death | Bound retries; persist outbox not in-flight only |
| iOS | Background URLSession quotas; ATS | Foreground coalesce; declare BG modes honestly |
| New Arch / Hermes | JS thread stalls amplify parallel fan-out | Cap concurrency; move parse off hot path |
| Hybrid H5 | Extra RTT if H5 bypasses BFF | Force H5 onto same aggregation edge |

## Fork reminder

Strip fetch/axios/NetInfo — timeout/cancel/retry/BFF options in `SKILL.md` remain.
