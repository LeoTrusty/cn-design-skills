---
name: cn-agent-run-lifecycle
description: >
  This skill should be used when the user asks about agent run lifecycle,
  thread_id, checkpoints, resume, cancel, durable execution, webhooks, cron
  triggers, SSE vs WebSocket streaming, dual streams, or connecting a frontend
  to a hosted agent. Design harness invocation and delivery. Use it whenever
  this concern is active, even if they do not name `cn-agent-run-lifecycle`.
---

# Run lifecycle & delivery

Own **how a run starts, persists, streams, pauses, resumes, and ends**.
Orchestration decides *what* to think/tool next; this block decides *how the
harness* identifies conversations, checkpoints progress, and delivers events
to clients (including **dual-stream** designs).

Harness also owns **tool registration/scheduling, context assembly hooks,
permissions boundary, and observability** — the model decides; the harness is
the **only** side-effect executor.

## When to reach for this

- Hosted agent server: thread/run ids, context per invocation, multi-tenancy keys.
- Durable runs: checkpoint, resume after crash/HITL, cancel, time-travel debug.
- Frontend integration: token stream + control events; SSE / WebSocket / both.
- Client subscription / reconnect / dispose-vs-cancel state machine.
- Async jobs, webhooks, cron / scheduled agents.

## When NOT to

- ReAct vs multi-agent *logic* — `cn-agent-orchestration`.
- Tool schema / receipts — `cn-agent-tool-protocol`.
- Who may approve a tool — `cn-agent-permissions-sandbox`.

## Clarify first

- **Interactive vs batch?** User waiting on tokens vs job finishes later.
- **Must survive process death?** Checkpoint store required?
- **HITL pause?** Sync wait vs async resume with webhook.
- **Client types?** Web, mobile, IDE — connection limits differ.
- **Fan-out?** One user many tabs; dispose viewer ≠ cancel run.

## The options

| Option | Use when |
|--------|----------|
| **thread_id + run_id + per-run context** (default) | Any production host |
| **Checkpointed durable execution** | Long tools, HITL, crash recovery |
| **SSE (or HTTP stream) for generation** | Server→client tokens / tool progress |
| **WebSocket (or separate control channel)** | Bidirectional control, voice, cancel under load |
| **Dual-stream: control + generation** | Token floods must not starve lifecycle/HITL |
| **Webhook / cron invoke** | Fire-and-forget or scheduled work |
| **Single multiplexed socket for everything** | Only tiny scale prototypes |
| **HITL pending with TTL** | Interactive cards; next user msg abandons stale pending |
| **Enqueue API + worker** | Long runs must not ride one HTTP request |
| **Append-only session log** (default for durable agents) | Need fork/replay/audit; not a mutable messages[] |
| **Turn / Step / Run layers** | Need precise pause, cancel, and settle semantics |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Sync request/response only | Simple | No progressive UX; timeouts | Need tokens or long tools |
| One WebSocket for tokens+control | One connection | Control starved; sticky LB; battery | Split channels under load |
| SSE-only | Cheap chat streaming | Weak client→server mid-stream | Need voice or rich cancel UX |
| Checkpoint every step | Resume / audit | Storage; avoid huge blobs in state | Tune what is checkpointed |
| Viewer close cancels run | Intuitive | Breaks multi-tab / background jobs | Separate dispose vs cancel |
| In-memory stream buffer only | Fast demo | Lost resume after restart | Persist events or snapshot+cursor |

## Behavior under stress

- **Disconnect mid-stream:** client must resume via cursor / snapshot, not assume
  delta replay alone. *Mitigate:* authoritative snapshot + `Last-Event-ID` / after=.
- **Token flood on shared socket:** cancel/HITL delayed. *Mitigate:* dual-stream.
- **Duplicate runners** after retry. *Mitigate:* run lease / idempotent start.
- **Stale HITL card:** user answers an old toolCallId. *Mitigate:* pending TTL;
  ordinary next message clears pending; resume only matching id.
- **Unlogged model context:** prompt contains text not in the durable log.
  *Mitigate:* **model-visible ⇔ logged** — anything the model saw must be reconstructible.
- **Abort mid-tools:** dangling tool_calls. *Mitigate:* drain started tools; synthesize
  skipped results for not-started calls; settle to idle (side effects may remain).
- **API concurrency ≠ graph concurrency.** *Mitigate:* separate limits for HTTP
  replicas, workers, and per-run max parallel tools.
- **Overload meltdown:** everything gets slow. *Mitigate:* queue depth alerts;
  **fast-fail** (reject new work) instead of unbounded queueing.
- **Proxy buffers SSE.** *Mitigate:* disable buffering; heartbeats; HTTP/2.
- **HTTP/1.1 six-connection limit** with many SSE tabs. *Mitigate:* HTTP/2 or
  separate stream origin.
- **Sticky session pain** for WS at scale. *Mitigate:* prefer SSE for generation;
  isolate WS service.

**Monitor:** time-to-first-token, reconnect success, cancel latency, orphan runs,
checkpoint size, stream disconnect rate.

## How to apply

1. Hosted mental model: **API enqueues → workers run → checkpoint →
   timeout/circuit/idempotent side effects → traces + quality SLIs**.
2. Define ids: thread (conversation), run (one invocation), message (unit of gen).
3. Pass per-run context (user/tenant/flags) separately from thread history.
4. Choose durability: what is checkpointed; HITL pause/resume contract.
5. Choose delivery: generation stream vs control channel; dual-stream if both.
6. Define cancel vs dispose-viewer; webhook completion for async.
   Detail the client subscription machine in `references/deep-dive.md`.
7. Provider notes → `references/providers/<server|local|dsh>.md`.
8. Decision table in the answer.

## Dos and don'ts

**Do**
- Treat thread_id and per-run context as independent.
- Make correctness depend on durable snapshots, not only ephemeral deltas.
- Split high-volume generation from low-volume control under production load.
- Document resume cursors and terminal events (`completed` / `failed`).
- Serialize mutating runs per conversation (chat-level mutex) when state races hurt.
- After stream end, allow client to reconcile via authoritative snapshot/REST.

**Don't**
- Don't cancel the server run just because one SSE viewer closed.
- Don't multiplex unrelated streams on one socket "for simplicity" at scale.
- Don't put huge files into checkpoint state.
- Don't rely on vendor APIs as the design — map to primitives above.
- Don't let the model execute side effects directly (bypass harness).

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| p95 run duration | Sync vs async + webhook |
| Concurrent streams / user | SSE limits; dual-stream need |
| Cancel SLA (ms) | Control channel design |
| Checkpoint size growth | What to store off-band |
| Reconnect resume success % | Cursor/snapshot quality |

## Choosing a provider

Default generic. Server / local / DeepSeek-Harness-style runtimes → providers.

## Related building blocks

- `cn-agent-orchestration` — *decides* steps inside a run
- `cn-agent-permissions-sandbox` — *HITL pause* points in the lifecycle
- `cn-agent-observability-evals` — *traces* runs and stream failures
- `cn-agent-runtime-cost` — *budgets* long durable runs
- `cn-agent-memory-context` — *thread vs cross-thread* store scope
- `cn-agent-architecture-diagram` — *draws* control vs generation channels

## References

- `references/providers/generic.md`
- `references/providers/server.md`
- `references/providers/local.md`
- `references/providers/dsh.md`
- `references/deep-dive.md`
