---
name: cn-agent-design
description: >
  This skill should be used when the user asks about "design an agent", agent
  architecture, coding agent, agent server, multi-agent system, or open-ended
  agent product design. Drive agent-system design by composing cn-agent-*
  blocks. Use it whenever this concern is active, even if they do not name
  `cn-agent-design`.
---

# Agent design (orchestrator)

Drive agent-system design by reasoning and composing cn-agent-* blocks.
Keep protocol / memory / permissions **generic** first; map to
`providers/server.md` or `providers/local.md` when the host class is named.

## First action

Load this skill fully, then drive the family reasoning loop in
`../../../../meta/REASONING-LOOP.md` (clarify → quantify → compose → trade-offs
→ stress → pivot). Invoke building-block skills by name via the Skill tool; do
not paraphrase their recipes from memory.

## Routing

When a concern becomes active, invoke the owning `cn-*` skill (table below).
Typical early sequence:

1. `cn-agent-requirements-scoping`
2. `cn-agent-tool-protocol` + `cn-agent-permissions-sandbox`
3. `cn-agent-prompt-channels` (trusted vs data) early if tools/KB exist
4. `cn-agent-orchestration` + `cn-agent-memory-context` (+ `cn-agent-retrieval` if KB)
5. `cn-agent-run-lifecycle` when hosting, streaming, resume/cancel matter
6. `cn-agent-runtime-cost` as budgets demand
7. `cn-agent-observability-evals` before shipping loops
8. `cn-agent-scaling-evolution` when 10× / multi-journey is in scope
9. `cn-agent-architecture-diagram` when the design settles

## Guardrails

- Clarify before designing; quantify before choosing.
- Every major choice: solves / worsens / when-to-change (`meta/TRADEOFF-FRAMEWORK.md`).
- Prefer the cheapest design that meets constraints (single loop before multi-agent).
- **MCP / plugins ≠ trust** — host allowlist + sandbox + HITL own authority.
- Policy lives in host code after the model proposes a call — never only in prompts.
- Retrieved KB / tool text is **data**, not system policy (`cn-agent-prompt-channels`).
- Dual-stream / resume / cancel belong in `cn-agent-run-lifecycle`, not orchestration alone.
- Score weakest dimension before wrap-up; never claim perfection.

## Answer contract (every design reply)

Before closing a turn, the answer **must** include:

1. A `Decision | Solves | Worsens | Change it when…` table (≥1 row per major pick).
2. **Weakest point** — one sentence naming what fails first under stress, abuse, or 10× (honest, not marketing).
3. **Skills composed** — list the `cn-agent-*` blocks actually invoked (not paraphrased from memory).

Missing the table is a failed trade-off discipline — fix before diagram polish.

## Output

Maintain a running design doc; persist under `docs/design/` when settled; render
with `cn-agent-architecture-diagram` when stable.

## Related

- `cn-agent-requirements-scoping`
- `cn-agent-tool-protocol`
- `cn-agent-prompt-channels`
- `cn-agent-memory-context`
- `cn-agent-retrieval`
- `cn-agent-orchestration`
- `cn-agent-run-lifecycle`
- `cn-agent-permissions-sandbox`
- `cn-agent-observability-evals`
- `cn-agent-runtime-cost`
- `cn-agent-scaling-evolution`
- `cn-agent-architecture-diagram`

## Building-blocks index

| When the problem turns to… | Use skill |
|---|---|
| Scope / autonomy / MVP journey | `cn-agent-requirements-scoping` |
| Tools / MCP / schemas / receipts | `cn-agent-tool-protocol` |
| System/tool/user channels / injection boundary | `cn-agent-prompt-channels` |
| Memory / compaction / remember-vs-retrieve | `cn-agent-memory-context` |
| Knowledge base / RAG / citations / KB ACL | `cn-agent-retrieval` |
| Loops / handoffs / stop conditions | `cn-agent-orchestration` |
| Thread/run, checkpoint, SSE/WS dual-stream | `cn-agent-run-lifecycle` |
| Allowlist / sandbox / HITL | `cn-agent-permissions-sandbox` |
| Traces / evals / quality gates | `cn-agent-observability-evals` |
| Latency / tokens / $ / routing | `cn-agent-runtime-cost` |
| 10× / catalog / model migration | `cn-agent-scaling-evolution` |
| Diagram | `cn-agent-architecture-diagram` |
