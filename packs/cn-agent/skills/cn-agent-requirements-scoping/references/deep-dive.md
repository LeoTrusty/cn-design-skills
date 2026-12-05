# Deep dive — requirements & scoping

## Autonomy ladder

| Level | Agent may | Human |
|-------|-----------|-------|
| L0 | Propose only | Does the action |
| L1 | Draft artifacts | Approves publish |
| L2 | Act in sandbox / staging | Approves prod / irreversible |
| L3 | Act in prod within policy | Audits samples / exceptions |

Climb the ladder with evidence from evals, not demos alone.

## Agent vs workflow test

Prefer **workflow + LLM steps** when:

- Steps are known and ordered
- Branching is finite
- Audit needs deterministic stages

Prefer **agent loop** when:

- Tool sequence is not known a priori
- Environment feedback changes the plan
- Exploration is part of the job

## MVP cut list

Keep: one journey, done predicate, minimal tools, budgets, basic HITL, logging.
Defer: multi-agent platform, long-term memory productization, self-improving prompts.

## Agent NFR / Runtime Spec (hosted)

Lock before feature Spec:

1. **Availability** — target, RTO/RPO, checkpoint resume after crash/deploy.
2. **Concurrency** — API replicas vs workers vs per-run `max_concurrency`; queue depth; overload = fast fail (e.g. 503), not global slowdown.
3. **Latency** — p95/p99, TTFT, per-node and end-to-end budgets.
4. **Resilience** — retry bounds, idempotency points, circuit breakers, degrade ladder.
5. **Observability** — run trace ids, quality SLIs, alerts, runbook, kill switch.
6. **Cost** — token/$ caps per task.

Acceptance methods required for each. Order: NFR → ADR → feature Spec → code.

