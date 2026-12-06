---
name: cn-delivery-env-promotion
description: >
  This skill should be used when the user asks about env promotion in software
  delivery / CI/CD / platform design. Design env promotion with options, trade-offs,
  and stress behavior. Use whenever this concern is active, even if they do not
  name `cn-delivery-env-promotion`.
---

# Environment topology and promotion

Choose **env graph** and **who/what may promote**. Options: classic N-envs; ephemeral previews; long-lived stage; prod-like soak.
Trade-offs: more envs catch drift vs cost/staleness; auto-promote speed vs safety.
Stress: stage≠prod config; broken promote ACL; sticky manual hotfixes bypassing path.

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
