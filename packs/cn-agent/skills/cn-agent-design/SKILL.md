---
name: cn-agent-design
description: >
  This skill should be used when the user asks about "design an agent", agent architecture, coding agent, agent server. Drive agent-system design by composing cn-agent-* blocks. Use it whenever this concern is active, even if they do not name `cn-agent-design`.
---

# Agent design (orchestrator)

Drive agent-system design by composing cn-agent-* blocks.

## First action

Load this skill fully, then drive the family reasoning loop in `../../../../meta/REASONING-LOOP.md` (clarify → quantify → compose → trade-offs → stress → pivot). Invoke building-block skills by name via the Skill tool; do not paraphrase their recipes from memory.

## Routing

See the building-blocks table in this file's pack README / remaining sections below. When a concern becomes active, invoke the owning `cn-*` skill.

## Guardrails

- Clarify before designing; quantify before choosing.
- Every major choice: solves / worsens / when-to-change (`meta/TRADEOFF-FRAMEWORK.md`).
- Prefer the cheapest design that meets constraints.
- Score weakest dimension before wrap-up; never claim perfection.

## Output

Maintain a running design doc; persist under `docs/design/` when settled; render with the pack diagram skill when stable.

## Related

- `cn-agent-requirements-scoping`
- `cn-agent-tool-protocol`
- `cn-agent-memory-context`
- `cn-agent-orchestration`
- `cn-agent-permissions-sandbox`
- `cn-agent-observability-evals`
- `cn-agent-runtime-cost`
- `cn-agent-scaling-evolution`
- `cn-agent-architecture-diagram`

## Building-blocks index

| When… | Use |
|---|---|
| Scope / autonomy | `cn-agent-requirements-scoping` |
| Tools / MCP / contracts | `cn-agent-tool-protocol` |
| Memory / context | `cn-agent-memory-context` |
| Loops / handoffs | `cn-agent-orchestration` |
| Permissions / sandbox | `cn-agent-permissions-sandbox` |
| Traces / evals | `cn-agent-observability-evals` |
| Latency / tokens / cost | `cn-agent-runtime-cost` |
| Local→server evolution | `cn-agent-scaling-evolution` |
| Diagram | `cn-agent-architecture-diagram` |
