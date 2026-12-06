---
name: cn-delivery-architecture-diagram
description: >
  This skill should be used when drawing delivery / CI/CD / release architecture
  diagrams for a cn-delivery design. Render a self-contained structural diagram
  of env promotion, gates, and release paths.
---

# Delivery architecture diagram

Render **env → gate → artifact → release → evidence** — not a logo wall of CI vendors.

## Method

1. Pick primary view: promotion path OR release traffic OR IaC ownership.
2. Boxes = ownership (CI, registry, env, progressive controller, secret store).
3. Edges = promote / deploy / rollback / observe.
4. Mark budgets (lead time path) and failure (rollback edge).
5. Mermaid/ASCII in-doc; sync with written decisions.

## Related

- `cn-delivery-design` — *owns* when to diagram
