# cn-mobile-offline-sync — provider: generic

| Knob | Starter | Notes |
|------|---------|-------|
| Offline class | Read-cache vs outbox | Don't claim "offline-first" for read-only |
| Conflict default | Server-wins or LWW per family | High-stakes → manual merge |
| Idempotency | Client request id on flush | Required for money/inventory |
| Poison handling | Dead-letter + visible failed item | Don't halt whole queue |
| Pending UX | Distinguish queued vs confirmed | Pair `error-ux` |
