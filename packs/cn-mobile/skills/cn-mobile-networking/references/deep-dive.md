# Networking — deep dive

## Retry policy sketch

| Call type | Retry | Requires |
|-----------|-------|----------|
| Idempotent read | Yes, bounded | Backoff + jitter |
| Non-idempotent write | Only with request id | Server dedupe |
| Upload large | Resume / durable queue | `cn-mobile-offline-sync` |
