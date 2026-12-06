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

## Engines

| Concern | Prefer |
|---------|--------|
| Engines | OkHttp / Darwin via Ktor — hide from public shared API |
| Cancel | Scope/`Job` cancel aligned with UI lifecycle |
| Auth / pinning | Plugins careful; see `cn-mobile-security` |

## Fork reminder

Strip Ktor/coroutine names — cancel/retry/idempotency in `SKILL.md` remain.
