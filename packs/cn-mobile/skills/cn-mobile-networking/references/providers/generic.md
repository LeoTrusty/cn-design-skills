# cn-mobile-networking — provider: generic

| Knob | Starter | Notes |
|------|---------|-------|
| Timeout | Per-endpoint; tighter on UX-critical | Avoid infinite hang |
| Retries | 0–2 idempotent GETs; writes need idempotency key | Jittered backoff |
| Cancel | On key/nav change | Prevents stale races |
| Pagination | Cursor preferred | Bound payload |
| Connectivity | Pause doomed calls; queue durable work | Pair offline-sync |
