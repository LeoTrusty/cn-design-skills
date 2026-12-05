# Deep dive — run lifecycle, dual-stream, client subscription

## Why dual-stream

Token/tool deltas are high volume. Lifecycle, cancel, and HITL are low volume
but latency-sensitive. Multiplexing both on one socket lets a token flood delay
control frames. Split channels; dedupe terminals by event id across both.

## Client subscription state machine (frontend ↔ hosted agent)

Goal: progressive tokens without tying run lifetime to a single browser tab, and
without losing cancel/HITL under load.

```text
[idle]
  → open CONTROL subscription (session / app lifetime)
  → load thread history + durable revisions
[ready]
  → user sends message → POST start run (auth + thread_id + context)
  → receive run_id / message_id (control and/or POST response)
[run_active]
  → open GENERATION stream scoped to message_id (SSE preferred)
  → first frame: authoritative snapshot (or empty draft)
  → apply ordered deltas (monotonic seq)
  → on terminal completed|failed (control and/or generation):
       reconcile by event id + message revision; close GENERATION
[settled]
  → keep CONTROL; do not cancel server run when leaving the view
  → optional: webhook already finalized async work

[reconnect]
  → CONTROL: resubscribe; fold missed lifecycle by revision
  → GENERATION: Last-Event-ID / ?after= cursor
  → if cursor invalid → replacement snapshot (never silent skip)

[cancel]
  → explicit CONTROL cancel(run_id) only
  → closing SSE / navigating away = dispose viewer ≠ cancel
```

### Rules

| Event | Client should | Must not |
|-------|---------------|----------|
| Tab hidden / route change | Dispose generation subscriber | Cancel run |
| Second tab opens same message | Second generation subscriber OK | Assume single consumer |
| HITL required | Show approve UI from CONTROL | Infer from token text alone |
| Proxy drop mid-SSE | Resume with cursor/snapshot | Replay inventing gaps |
| Run done via webhook | Refresh thread from API | Require open SSE |

### Wire choices (deploy)

- **Generation:** POST + SSE (or message-scoped SSE); HTTP/2; disable buffering;
  heartbeat comments when idle.
- **Control:** long-lived WS or low-volume SSE for lifecycle / cancel / HITL /
  multi-tab signals.
- **Auth:** same scheme as REST where possible; short-lived tokens on streams.
- Vendor `runs.stream` / SDK helpers map onto this machine — design the states
  first, then the client library.

## Minimal sketch (unchanged idea)

```text
1. Open control subscription (session lifetime)
2. Start run → receive run_id / message_id
3. Open generation stream for active message
4. Apply ordered deltas; on terminal, reconcile snapshot
5. Dispose generation when message settles or leaves view
6. Cancel run only via explicit control — not by closing SSE
```

## Resume

Authoritative snapshot + `after` / Last-Event-ID. If cursor invalid, send a
fresh snapshot rather than silently skipping.

## Lease fencing (hosted workers)

When a worker holds a run lease and another claims after expiry, use a **fencing token** (monotonic lease generation) on every write: stale workers must lose. Checkpoint writes and side-effect commits check the token; otherwise double-execution after false timeout.

## Stream reconcile

UI may reconnect mid-token. Prefer **seq** or event ids on control frames; client merges generation chunks by run_id + offset. Do not treat socket close as cancel — only an explicit cancel RPC / control event.
