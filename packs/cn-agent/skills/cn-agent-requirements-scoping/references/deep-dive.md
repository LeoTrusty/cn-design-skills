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
