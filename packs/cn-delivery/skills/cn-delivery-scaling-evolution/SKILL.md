---
name: cn-delivery-scaling-evolution
description: >
  This skill should be used when delivery must evolve for more teams, more
  services, higher deploy throughput, or platform consolidation. Plan 10×
  delivery evolution without premature platformization.
---

# Scaling evolution (delivery)

Grow delivery architecture with **team count and deploy throughput**, not fashion.

## When to / When NOT

**When:** multiple teams share pipelines; golden-path pressure; conflicting
release freezes; platform consolidation debates.

**NOT:** using **DORA scorecards to rate platform/DevEx teams**. Application
teams own throughput & stability (`cn-delivery-dora-budget`). Platform teams
measure enablement instead.

## Options

| Option | Use when |
|--------|----------|
| Single pipeline template | 1–2 teams, shared stack |
| Per-service pipelines + shared actions | Many services, shared gates |
| Internal developer platform (golden paths) | Repeated toil + many teams |
| Multi-zone / multi-region promote | Latency/failover requires it |

## Platform-team success metrics (not DORA ranks)

Prefer:

- Golden-path **adoption / self-serve promote success**
- Toil removed (ticket queue time, manual gate count)
- Time-to-first-deploy for a new service on the path

Do **not** grade the platform org on product teams' deploy frequency or CFR.

## Trade-offs

Platformization cuts toil but risks monoculture and ticket queues. Split pipelines
when release cadence diverges — not because "microservices need micro-CI" dogma.

## Change it when

Evidence of deploy queue / conflicting freezes / distinct compliance regimes.

## Related

- `cn-delivery-env-promotion` / `cn-delivery-ci-gates`
- `cn-delivery-dora-budget` — *application* budgets; not platform KPI
- Backend service split → link `cn-backend-service-decomposition` (don't copy)
