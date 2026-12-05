# Deep dive — scaling & evolution

## Lever order (default)

1. Fix tools/receipts/done predicates (quality)
2. Caps, truncation, caching, routing (cost/latency)
3. Permissions/HITL (safety)
4. Memory tiers (context pain)
5. Orchestration complexity / multi-agent (only with evidence)
6. Platform extraction (multiple products share runtime)

Skipping to (5)/(6) is a common failure mode.

## Model migration checklist

- Freeze eval suite; run old vs new
- Compare $/success and p95, not only win rate
- Canary; watch tool-arg regression
- Update judges if tied to old model quirks

## Catalog growth

Each new tool needs: schema, risk tier, policy, receipt, eval case, owner.
No owner → no merge.
