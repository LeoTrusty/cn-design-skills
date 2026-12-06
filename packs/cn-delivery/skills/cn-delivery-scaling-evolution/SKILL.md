---
name: cn-delivery-scaling-evolution
description: >
  This skill should be used when delivery must evolve for more teams, more
  services, higher deploy throughput, or platform consolidation. Plan 10×
  delivery evolution without premature platformization.
---

# Scaling evolution (delivery)

Grow delivery architecture with **team count and deploy throughput**, not fashion.

## Options

| Option | Use when |
|--------|----------|
| Single pipeline template | 1–2 teams, shared stack |
| Per-service pipelines + shared actions | Many services, shared gates |
| Internal developer platform (golden paths) | Repeated toil + many teams |
| Multi-zone / multi-region promote | Latency/failover requires it |

## Trade-offs

Platformization cuts toil but risks monoculture and ticket queues. Split pipelines
when release cadence diverges — not because "microservices need micro-CI" dogma.

## Change it when

Evidence of deploy queue / conflicting freezes / distinct compliance regimes.

## Related

- `cn-delivery-env-promotion` / `cn-delivery-ci-gates`
- Backend service split → link `cn-backend-service-decomposition` (don't copy)
