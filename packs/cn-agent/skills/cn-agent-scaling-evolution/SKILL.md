---
name: cn-agent-scaling-evolution
description: >
  This skill should be used when the user asks how an agent system should evolve,
  scale to more tools/users/tasks, migrate models, add multi-agent, or grow from
  MVP to platform. Method for staged evolution. Use it whenever this concern is
  active, even if they do not name `cn-agent-scaling-evolution`.
---

# Scaling & evolution (Method)

Grow agent systems along **measured bottlenecks**: quality, cost, latency,
safety, coverage — not along fashion (more agents, more memory, more models).

## When to reach for this

- MVP works; traffic or scope is increasing.
- Cost/latency/quality ceilings hit.
- Considering multi-agent, memory products, or model migrations.
- Org wants a roadmap for agent capability.

## When NOT to

- Greenfield with no MVP metrics — `cn-agent-requirements-scoping` first.
- Single bugfix — owning Component skill.
- Pure infra scale without agent semantics — still keep run budgets.

## Clarify first

- **Bottleneck evidence?** Traces / evals / $ / incident reviews.
- **New journeys or same journey × volume?**
- **Team capacity** for evals and policy as surface area grows.
- **Compatibility** needs when changing tools/models.

## Method steps

1. **Baseline** — success, $/success, p95, incidents, HITL load.
2. **Name the bottleneck** — one primary (quality | cost | latency | safety | coverage).
3. **Pick the smallest lever** — prompt/tool fix → routing → memory → multi-agent.
4. **Gate** — eval suite + canary; rollback plan.
5. **Expand surface** — new tools/journeys only with policy + evals attached.
6. **Revisit autonomy** — promote levels only with evidence.
7. **Document** — what changed, what deferred, new failure modes.

## Evolution stages (typical)

| Stage | Focus | Avoid |
|-------|-------|-------|
| MVP | One journey, caps, logs | Platform rewrite |
| Harden | Evals, HITL, sandbox | Fancy multi-agent |
| Efficient | Cache, route, truncate | Quality regressions |
| Expand | New tools/journeys | Unbounded catalog |
| Platform | Shared runtimes/policy | One-off forks per team |

## Decision cues

| Bottleneck | Try first |
|------------|-----------|
| Quality failures | Better tools/receipts, verifier, evals |
| $ too high | Truncate, cache, route, fewer steps |
| Latency | Parallel safe reads, smaller models, cache |
| Safety incidents | Permissions, HITL, allowlist tighten |
| Coverage gaps | New journey scoping — not more agents blindly |
| Ops toil | Deterministic workflow islands |

## Behavior under stress

- **Harness self-edit ≠ RSI:** patching prompts/plugins ≠ long-horizon self-improvement.
  *Mitigate:* bounded edit surface; benchmark gate; human approve; never auto-edit the
  core loop/validator without versioning + rollback.

## Deliverable shape

- Bottleneck statement with metrics
- Ordered levers with expected effect
- Gate (evals/canary) + rollback
- Explicit non-changes this phase

## Related building blocks

- `cn-agent-observability-evals` — evidence
- `cn-agent-runtime-cost` — efficiency levers
- `cn-agent-orchestration` — when multi-agent is justified
- `cn-agent-requirements-scoping` — new journeys

## References

- `references/deep-dive.md`
