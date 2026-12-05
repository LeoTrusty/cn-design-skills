---
name: cn-mobile-design
description: >
  This skill should be used when the user asks about "design a mobile app", React Native / Flutter / KMP architecture, app system design. Drive open-ended mobile app design by composing cn-mobile-* blocks. Use it whenever this concern is active, even if they do not name `cn-mobile-design`.
---

# Mobile design (orchestrator)

Drive open-ended mobile app design by composing cn-mobile-* blocks.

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

- `cn-mobile-requirements-scoping`
- `cn-mobile-navigation`
- `cn-mobile-client-state`
- `cn-mobile-offline-sync`
- `cn-mobile-runtime-perf`
- `cn-mobile-app-lifecycle`
- `cn-mobile-error-ux`
- `cn-mobile-scaling-evolution`
- `cn-mobile-architecture-diagram`

## Building-blocks index

| When… | Use |
|---|---|
| Scope / platforms | `cn-mobile-requirements-scoping` |
| Navigation / deep links | `cn-mobile-navigation` |
| Client state | `cn-mobile-client-state` |
| Offline / conflicts | `cn-mobile-offline-sync` |
| Perf / cold start / jank | `cn-mobile-runtime-perf` |
| Lifecycle | `cn-mobile-app-lifecycle` |
| Error / degraded UX | `cn-mobile-error-ux` |
| 10× evolution | `cn-mobile-scaling-evolution` |
| Diagram | `cn-mobile-architecture-diagram` |
