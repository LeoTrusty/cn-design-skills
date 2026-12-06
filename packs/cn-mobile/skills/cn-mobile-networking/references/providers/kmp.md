# cn-mobile-networking — provider: kmp

**Ktor** client in common; platform engines under the hood.

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| On-demand fetch | Ktor request in shared repository |
| Prefetch on intent | Shared use-case called from platform |
| Parallel / sequential | coroutines `async` / sequential |
| Timeout + retry + backoff | Ktor timeout plugin + bounded retry |
| Idempotent write + request id | Shared header convention |
| Pagination / cursor | Shared paging models |
| Cancel in-flight | Coroutine `Job` cancel on scope clear |
| Connectivity-aware | expect connectivity; pause callers |
| Client API facade | Shared API client / repository in commonMain |
| BFF / screen aggregation | Shared API client to shaped edge; DTOs in common |

## Engines

| Concern | Prefer |
|---------|--------|
| Engines | OkHttp / Darwin via Ktor — hide from public shared API |
| Cancel | Scope/`Job` cancel aligned with UI lifecycle |
| Auth / pinning | Plugins careful; see `cn-mobile-security` |
| H5 + native | Shared BFF contract objects; host still platform |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | WorkManager vs process death mid-POST | Idempotent request id + outbox |
| iOS | BGTaskScheduler not a guarantee | Resume flush on foreground |
| KMP share | Engines differ; timeouts must be shared policy | Put timeout/retry knobs in common |
| Compose Multiplatform | UI share does not share URLSession/OkHttp quirks | expect/actual engines; one BFF DTO |
| Hybrid | Bridge ≠ transport | H5 still uses networking/BFF rules |

## Fork reminder

Strip Ktor/coroutine names — cancel/retry/idempotency/BFF in `SKILL.md` remain.
