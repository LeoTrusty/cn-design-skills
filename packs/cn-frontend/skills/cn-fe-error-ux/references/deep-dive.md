# Error & degraded UX — deep dive

## Interview drills

| Prompt | Design answer |
|--------|----------------|
| ErrorBoundary vs try/catch in fetch? | Boundary = render; fetch errors = state |
| Empty vs error? | No data after success ≠ failed load |
| Optimistic failure? | Rollback + message; don't leave lying UI |

## EVAL-ONLY

Cute empty-state copy catalogs; HTTP status code trivia without UX mapping.
