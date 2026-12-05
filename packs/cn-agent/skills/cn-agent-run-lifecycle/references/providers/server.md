# Server / hosted — run lifecycle

## Defaults

- **Dual-stream (recommended under load):**
  - Control: low-volume lifecycle / HITL / cancel (WS or dedicated SSE).
  - Generation: high-volume token/tool progress (POST+SSE or message-scoped SSE).
- Prefer SSE for server→client tokens; WS when client must push continuously (audio) or needs robust mid-run control.
- Checkpoint store durable across workers; run lease prevents double execution.
- Async: webhook/cron for completion; client may disconnect.
- HTTP/2 for SSE; disable proxy buffering; heartbeat comments on idle streams.
- Auth on streams = same as REST where possible.

## Mapping note

Vendor "Agent Server / thread / runs.stream" map to these primitives — design
against ids, checkpoints, and channels, not a single vendor SDK.

## Stress notes

- Multi-tab: multiple generation subscribers; terminal event dedupe by event id.
- Sticky LB only for stateful WS; keep generation mostly stateless+cursor.
