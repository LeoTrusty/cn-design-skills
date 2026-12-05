---
name: cn-frontend-design
description: >
  This skill should be used when the user asks about "design the frontend", "React app architecture", "UI architecture", high-level frontend design. Drive open-ended web frontend design by reasoning and composing cn-fe-* blocks. Use it whenever this concern is active, even if they do not name `cn-frontend-design`.
---

# Frontend design (orchestrator)

Drive open-ended web frontend design by reasoning and composing cn-fe-* blocks.

## First action

Load this skill fully, then drive the family reasoning loop in `../../../../meta/REASONING-LOOP.md` (clarify → quantify → compose → trade-offs → stress → pivot). Invoke building-block skills by name via the Skill tool; do not paraphrase their recipes from memory.

## Routing

When a concern becomes active, invoke the owning `cn-*` skill (table below). Typical early sequence:

1. `cn-fe-requirements-scoping`
2. `cn-fe-ux-budget`
3. `cn-fe-routing` + `cn-fe-view-composition`
4. `cn-fe-client-state` ↔ `cn-fe-server-state` + `cn-fe-data-fetching`
5. `cn-fe-error-ux` / `cn-fe-rendering-perf` as budgets demand
6. `cn-fe-scaling-evolution` when 10× is in scope
7. `cn-fe-architecture-diagram` when the design settles

## Guardrails

- Clarify before designing; quantify before choosing.
- Every major choice: solves / worsens / when-to-change (`meta/TRADEOFF-FRAMEWORK.md`).
- Prefer the cheapest design that meets constraints.
- Keep remote authority out of client stores (ownership boundary).
- Never copy server-cache snapshots into a client store "for global access" — store **ids**, read entities from server state.
- Score weakest dimension before wrap-up; never claim perfection.

## Answer contract (every design reply)

Before closing a turn, the answer **must** include:

1. A `Decision | Solves | Worsens | Change it when…` table (≥1 row per major pick).
2. **Weakest point** — one sentence naming what fails first under stress or 10× (honest, not marketing).
3. **Skills composed** — list the `cn-fe-*` blocks actually invoked (not paraphrased from memory).

Missing the table is a failed trade-off discipline — fix before diagram polish.

## Output

Maintain a running design doc; persist under `docs/design/` when settled; render with the pack diagram skill when stable.

## Related

- `cn-fe-requirements-scoping`
- `cn-fe-ux-budget`
- `cn-fe-routing`
- `cn-fe-client-state`
- `cn-fe-server-state`
- `cn-fe-data-fetching`
- `cn-fe-rendering-perf`
- `cn-fe-error-ux`
- `cn-fe-scaling-evolution`
- `cn-fe-architecture-diagram`

## Building-blocks index

| When the problem turns to… | Use skill |
|---|---|
| Scope / MVP screens | `cn-fe-requirements-scoping` |
| Budgets (TTI, interaction) | `cn-fe-ux-budget` |
| URLs / navigation IA | `cn-fe-routing` |
| Layout vs features | `cn-fe-view-composition` |
| Local UI state | `cn-fe-client-state` |
| Remote/cache state | `cn-fe-server-state` |
| Fetch / invalidate | `cn-fe-data-fetching` |
| Render / bundle perf | `cn-fe-rendering-perf` |
| Error / empty / deny | `cn-fe-error-ux` |
| 10× evolution | `cn-fe-scaling-evolution` |
| Diagram | `cn-fe-architecture-diagram` |
