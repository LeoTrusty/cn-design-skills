# Generic — run lifecycle

## Defaults

- Ids: thread (conversation), run (invocation), optional message (generation unit).
- Per-run context (user/tenant/flags) independent of thread history.
- Generation stream ≠ control channel when both tokens and cancel/HITL matter.
- Dispose viewer ≠ cancel run.
- Resume via snapshot + cursor, not delta-only faith.

## Anti-patterns

- One WebSocket carrying tokens + control at high QPS.
- Cancelling server work when a tab closes.
- Huge blobs inside checkpoints.
