# cn-mobile-networking — provider: generic

| Knob | Starter | Notes |
|------|---------|-------|
| API facade | One remote source / repository boundary per feature or shared client | Screens never build URLs |
| Edge catalog | Every client-facing op: path + kind + wire | BFF=skip ⇒ list Direct APIs |
| Interaction map | key / query·mutation / enabled / stale / onSuccess | TanStack vocabulary; SoT explicit |
| Wire DTO map | At facade; cache domain/normalized models | Pair `cn-mobile-remote-state` |
| Error envelope | Typed failures incl. HTTP 200 + business error body | Feed `cn-mobile-error-ux` |
| BFF vs direct | Direct if 1 stable resource; else per-family BFF when waterfall/bytes miss budget | Gateway ≠ BFF |
| Timeout | Per-endpoint; tighter on UX-critical | Avoid infinite hang |
| Retries | 0–2 idempotent GETs; writes need idempotency key | Jittered backoff |
| Cancel | On key/nav change | Prevents stale races |
| Pagination | Cursor preferred | Bound payload |
| Connectivity | Pause doomed calls; queue durable work | Pair offline-sync |
