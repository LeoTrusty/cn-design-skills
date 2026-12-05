# Generic — orchestration

## Defaults

- Single ReAct-style loop with hard caps (steps, time, $).
- Stop when done predicate is met **or** abort predicates fire.
- Circuit-break after N identical tool failures; ask the user.
- Parallelise only independent read-only (or isolated) work.
- Multi-agent only with a written handoff schema and shared budget.
- Prefer code-level state machine for stages; LLM for fuzzy decisions inside stages.

## Anti-patterns

- "Agent team" with no owner of the done condition.
- Unbounded while(true) tool loops.
- Free-form chat between agents as the only coordination protocol.
