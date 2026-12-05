# Deep dive — run lifecycle & dual-stream

## Why dual-stream

Token/tool deltas are high volume. Lifecycle, cancel, and HITL are low volume
but latency-sensitive. Multiplexing both on one socket lets a token flood delay
control frames. Split channels; dedupe terminals by event id across both.

## Client sketch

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
