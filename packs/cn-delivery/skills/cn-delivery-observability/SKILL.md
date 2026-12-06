---
name: cn-delivery-observability
description: >
  This skill should be used when the user asks about delivery observability in software
  delivery / CI/CD / platform design. Design delivery observability with options, trade-offs,
  and stress behavior. Use whenever this concern is active, even if they do not
  name `cn-delivery-observability`.
---

# Release evidence and deploy markers

Emit **deploy events**, version/digest in runtime, gate canary on golden signals.
Link app RUM/SLO to FE/BE observability — do not duplicate product journey analytics here.
Trade-offs: rich evidence vs noise; shared dashboards vs team silos.
Stress: deploy without marker; alert storms on roll; missing owner on page.

## Status

**Scaffold** — deepen via `cn-skill-distill`. Keep forces vendor-neutral; map in
`references/providers/` when a vendor is named.

## Clarify first

- What fails if this slice is wrong?
- Blast radius of a bad change?
- Who is allowed to act in prod?

## How to apply

1. Clarify ownership and blast radius.
2. Pick cheapest option that meets `cn-delivery-dora-budget`.
3. Write Decision | Solves | Worsens | Change it when…
4. Stress at least: bypass, partial failure, rollback interaction.
5. Provider → `references/providers/<x>.md` if named; else generic.

## Dos and don'ts

**Do:** Prefer explicit promotion and rollback units.  
**Don't:** Equate green CI with prod authz; don't deep-write app domain logic here.

## Related

- `cn-delivery-design` — *orchestrates*
- `cn-delivery-dora-budget` — *sets* numbers that force picks
