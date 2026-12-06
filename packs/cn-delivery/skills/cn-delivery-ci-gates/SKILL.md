---
name: cn-delivery-ci-gates
description: >
  This skill should be used when the user asks about CI gates in software
  delivery / CI/CD / platform design. Design CI gates with options, trade-offs,
  and stress behavior. Use whenever this concern is active, even if they do not
  name `cn-delivery-ci-gates`.
---

# CI quality and policy gates

Choose **required checks** vs advisory; policy-as-code; artifact provenance.
Options: required status checks; signed artifacts; SBOM/license gates; progressive required suites.
Trade-offs: stricter gates lower CFR vs lead time; flake kills frequency.
Stress: flake storms; bypassed protected branches; green on wrong SHA.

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
