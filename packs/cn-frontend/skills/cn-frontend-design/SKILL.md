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

See the building-blocks table in this file's pack README / remaining sections below. When a concern becomes active, invoke the owning `cn-*` skill.

## Guardrails

- Clarify before designing; quantify before choosing.
- Every major choice: solves / worsens / when-to-change (`meta/TRADEOFF-FRAMEWORK.md`).
- Prefer the cheapest design that meets constraints.
- Score weakest dimension before wrap-up; never claim perfection.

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
