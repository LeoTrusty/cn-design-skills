# cn-fe-error-ux — provider: generic

## Blame → UX

| Blame | Presentation | CTA |
|-------|--------------|-----|
| Validation | Inline field | Fix input |
| Not found | Page/section empty | Go back / search |
| Forbidden | Deny | Request access / switch user |
| Network / 5xx | Retryable error | Retry with backoff |
| Offline | Banner | Retry when online |
| Partial optional fail | Degrade quietly + local retry | Continue core journey |

## Skeleton rule

Match final layout geometry. If wait exceeds interaction budget, swap to
explicit error — never infinite shimmer.
