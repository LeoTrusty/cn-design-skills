# Server / hosted — run lifecycle & deployment

## Defaults

- **Ids:** `thread_id` (conversation) ⊥ per-run `context` (user/tenant/flags/keys).
- **Dual-stream under load:**
  - Control: lifecycle / HITL / cancel (WS or dedicated low-volume SSE).
  - Generation: tokens / tool progress (POST+SSE or message-scoped SSE).
- Prefer SSE for server→client tokens; WS when client must push continuously (audio) or needs robust mid-run control.
- Checkpoint store durable across workers; **run lease** prevents double execution.
- Async: webhook / cron invoke; client may disconnect; dispose viewer ≠ cancel run.
- HTTP/2 for SSE; disable proxy buffering; heartbeat on idle streams.
- Auth on streams ≈ REST auth.

## Multi-tenancy & auth (deploy)

- End-user identity from **your** auth layer; bind tools/memory/KB to that principal.
- Workspace RBAC (who may deploy/configure agents) ≠ end-user tool authorization.
- Inject short-lived credentials at execution; sandbox egress proxy may inject without giving raw keys to model/code.
- Namespace stores by `user_id` (default) or stricter org scopes with host-only writes.

## Persistence backends (deploy)

| Need | Pattern |
|------|---------|
| Thread scratch only | Checkpoint/state backend; avoid huge files in checkpoints |
| Cross-thread memory | Namespaced store; composite with scratch paths |
| Code execution | Isolated sandbox; thread-scoped (fresh) vs assistant-scoped (shared + TTL) |
| Host disk/shell in prod | **Do not** — use sandbox/backends |

Seed sandbox (skills/memories upload) before run; download artifacts after; path-traversal-safe names.

## Durability

- Checkpoint each meaningful step for resume after crash/HITL/timeout.
- Time-travel / rewind is a debug/ops feature on checkpoint history — not a substitute for receipts on irreversible ops.
- HITL: sync wait or async resume via webhook with expired-approval rejection.

## Mapping note

Vendor Agent Server / `runs.stream` / managed runtimes map to these primitives —
design against ids, checkpoints, channels, tenancy, and backends, not one SDK.

## Stress notes

- Multi-tab generation subscribers; dedupe terminals by event id.
- Sticky LB only for stateful WS; keep generation cursor-based where possible.
- Assistant-scoped sandboxes accumulate state — TTL / snapshot / cleanup required.
