---
name: cn-delivery-dora-budget
description: >
  This skill should be used when setting DORA metrics, deployment frequency,
  change lead time, change failure rate, MTTR, deployment rework, or other
  delivery performance budgets that force pipeline architecture. Use whenever
  this concern is active.
---

# DORA & change budgets

Write **numbers that force delivery architecture**. Without budgets, "faster CI"
is taste. Split every conversation into **throughput** and **stability** — then
map misses to concrete compose moves.

## When to / When NOT

**When:** after scoping; anyone says "ship faster" / "more reliable releases"
without numbers; comparing release shapes or gate strictness.

**NOT:**
- Invent fake precision or silently tighten prior targets without evidence.
- Skip measurement forever after setting aspirational targets.
- **Score platform-engineering teams with DORA.** Application/product teams own
  throughput & stability; platform teams measure enablement (golden-path adoption,
  self-serve promote success, toil removed) — see `cn-delivery-scaling-evolution`.
- Force every team onto a published "elite" band. Org baseline + **初值待测** first.

## Clarify first

- Product class? (internal tool vs regulated prod)
- **Lead-time definition:** default = **commit into version control → production**.
  If the team means idea→launch or ticket→prod, **name it explicitly** — never
  silently mix definitions in one table.
- Who feels lead time? (authoring laptop wait vs merge queue vs env promote)
- Field (measured) vs aspirational targets?
- Which journeys are critical? (hotpath service vs docs site)

## Method steps

1. Name critical delivery journeys (hotpath service vs docs site).
2. Split budgets into two columns and set starters (org baseline; mark
   **初值待测** if speculative):

   | Dimension | Metrics |
   |-----------|---------|
   | **Throughput** | Deployment frequency; change lead time |
   | **Stability** | Change failure rate; time to restore (MTTR) |

   Optional fifth conversation metric: **deployment rework rate** (share of
   deployments that are unplanned because of a production incident). Mark
   初值待测 until instrumented — do not treat as a vanity leaderboard.
3. Map miss → forced moves:

   | Miss | Forced moves |
   |------|----------------|
   | Slow lead time | Smaller batches; shorter CI; fewer serial env waits; clearer promote ACL |
   | Low deploy frequency | Auto-promote policy; reduce batch size; flake quarantine |
   | High change failure rate | Stronger gates; canary / progressive; better test pyramid |
   | High MTTR | Rollback automation; stop-the-line; runbooks; deploy markers |
   | High rework rate | Better progressive exit criteria; incident learning into gates |

4. When speeding merge/review, keep **rollback rate / incident rate** as
   guardrails: review time down + rollback up = cost moved to repair, not saved.
5. Write assumptions beside every number. Hand off to compose skills.

## Numbers that matter (starter)

| Budget | Good starting conversation | Forces |
|--------|---------------------------|--------|
| Deploy frequency | Team-set (e.g. daily / on-merge) | Batch size; auto-promote policy |
| Lead time (commit→prod) | Hours→days band | CI length; review; env waits |
| Change fail rate | ≤ ~15% conversation starter | Canary; test pyramid; progressive |
| MTTR | Minutes→hours band | Rollback automation; runbooks |
| Deployment rework rate (可选) | Trend vs absolute; 初值待测 | Incident-driven deploy hygiene |
| Prod promote sign-off | 0 / 1 / CAB | Gate placement |

Silent invent-stricter than prior without evidence = contract miss.

## Pitfalls

- Mixing idea→launch with commit→prod in one KPI.
- Using DORA to rank platform/DevEx teams.
- Publishing elite targets with no measurement path.
- Optimizing throughput while ignoring rollback/incident guardrails.

## Related

- `cn-delivery-requirements-scoping` — *feeds* journeys
- `cn-delivery-ci-gates` / `cn-delivery-release-strategy` / `cn-delivery-progressive-delivery` / `cn-delivery-rollback` — *spend* budgets
- `cn-delivery-scaling-evolution` — *owns* platform-team success metrics (not DORA scorecards)
- `cn-delivery-observability` — *supplies* deploy markers for CFR/MTTR attribution
