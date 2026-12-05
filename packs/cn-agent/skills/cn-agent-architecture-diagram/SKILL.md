---
name: cn-agent-architecture-diagram
description: >
  This skill should be used when the user asks for an agent architecture
  diagram, system sketch, control-flow drawing, or how to communicate agent
  design visually. Method for diagramming agent systems. Use it whenever this
  concern is active, even if they do not name `cn-agent-architecture-diagram`.
---

# Architecture diagram (Method)

Produce a **readable** diagram of control flow, trust boundaries, and data
stores — not a kitchen-sink box salad. One primary view per question.

## When to reach for this

- Design review / RFC / onboarding.
- Explaining HITL, sandbox, or multi-agent handoffs.
- Aligning stakeholders on boundaries.

## When NOT to

- Substituting for actual policy/tool design — diagram last or in parallel.
- Pixel-perfect infra diagrams when a loop sketch suffices.

## Clarify first

- **Show runtime plane?** Queue/workers/checkpoint/obs — not only the think/tool loop.

- **Audience?** Eng, security, exec — depth differs.
- **Question the diagram answers?** Loop? Trust? Deployment?
- **Notation constraints?** Mermaid / whiteboard / Figma.

## Method steps

1. **Pick one view** — control loop | trust/permissions | deployment | data/memory.
2. **List actors** — user, host, model, tools, stores, HITL.
3. **Draw trust boundaries** — what crosses sandbox / tenant / network.
4. **Show the happy path** then 1–2 failure/HITL branches max.
5. **Annotate budgets** — caps, queues, receipts where relevant.
6. **Legend** — sync vs async, trusted vs untrusted data.
7. **Link** to Component decisions (don't duplicate full prose).

## View cheat sheet

| View | Boxes | Edges |
|------|-------|-------|
| Control loop | Orchestrator, model, tools, user | propose / execute / receive |
| Trust | Allowlist, sandbox, vault, HITL | authorize / deny |
| Memory | Working, session, durable | read/write with gates |
| Retrieval | KB index, retrieve tool | cite / ACL |
| Delivery | Control vs generation streams | resume / cancel |
| Multi-agent | Router, workers | handoff packets |

## Dos and don'ts

**Do**
- Mark untrusted channels (tool output, web, user paste).
- Show where policy is enforced (host, not model).
- Keep one page; split views instead of densifying.

**Don't**
- Don't draw every MCP server as equal-trust peers without a host.
- Don't omit stop/abort and HITL if they exist in the design.
- Don't use animation-heavy slides as the source of truth — export a static sketch.

## Deliverable shape

- Primary diagram (Mermaid or ASCII acceptable)
- 3–6 bullet callouts: boundaries, caps, open questions
- Pointers to owning skills

## Related building blocks

- All Components — diagram reflects their decisions
- `cn-agent-run-lifecycle` — dual-stream / checkpoint edges
- `cn-agent-retrieval` — KB boundary vs memory
- `cn-agent-requirements-scoping` — what to show for MVP

## References

- `references/deep-dive.md`
