---
name: cn-agent-orchestration
description: >
  This skill should be used when the user asks about agent orchestration,
  ReAct loops, planners, multi-agent routing, handoffs, supervisors, stop
  conditions, tool-loop control, or how agents are scheduled and composed.
  Design single- and multi-agent control flow. Use it whenever this concern is
  active, even if they do not name `cn-agent-orchestration`.
---

# Orchestration

Own the **control loop**: when to think, call tools, ask the user, hand off, or
stop. Prefer the simplest loop that meets reliability goals; multi-agent is a
cost and failure-mode multiplier, not a default flex.

## When to reach for this

- Tool-using agents that need retries, caps, and stop rules.
- Routing across specialists; supervisor / worker patterns.
- Long-running tasks with checkpoints and human interrupts.
- Parallel tool calls vs serial dependencies.

## When NOT to

- Single-shot completion with no tools — no loop needed.
- Tool schema details — `cn-agent-tool-protocol`.
- Who may approve a call — `cn-agent-permissions-sandbox`.

## Clarify first

- **Success criteria?** Observable done condition, not "model feels done".
- **Max steps / wall time / $ budget?** Hard caps required.
- **Needs specialists?** Or one agent with tools enough?
- **Parallelism?** Independent tools vs strict data dependencies.
- **Human cadence?** Clarify upfront vs interrupt mid-flight.

## The options

| Option | Use when |
|--------|----------|
| **Single ReAct-style loop** (default) | Most product agents |
| **Plan-then-execute** | Clear multi-step with reviewable plan |
| **Router → specialists** | Disjoint domains / toolsets |
| **Supervisor + workers** | Parallel subtasks with merge |
| **Deterministic workflow + LLM steps** | Compliance / fixed stages |
| **Swarm / free debate** | Rare research; high cost & chaos |
| **Typed stop / focus judgment** | Cheap CONTINUE/HALT or next-focus (`cn-agent-typed-judgment`) |
| **Plan shell + ReAct steps** | Need reviewable 3–7 step outline; adapt inside steps |
| **Fast vs deep path** | Interactive latency vs isolated deep gather |
| **Subagent as optional seam** | Delegation is not required inside the base loop |
| **One-shot vs continuable child** | Fire-and-forget vs durable child session |
| **Scripted workflow (no checkpoint)** | One-shot DAGs; no resume/nest budgets |
| **Planner / Generator / Evaluator** | Long builds: contract first; independent evidence accept |
| **Audit ≠ implement** | Separate review-only passes from mutating loops |
| **Fix-contract path** | Bugfix with aligned repro/root-cause/AC — not the happy-path loop |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Single loop | Debuggable; cheap | May thrash on hard tasks | Add planner or specialist when stuck rate high |
| Plan-then-execute | Human-reviewable | Stale plans; upfront latency | Dynamic domains → interleaved ReAct |
| Multi-agent | Separation of concerns | Handoff loss; cost ×N | Collapse if workers share same tools |
| Super-agent with all tools | Simple mental model | Context blow-up; fat allowlist | Prefer Host+specialists when tools/roles diverge |
| Isolated sub (default) | Clean context/permissions | Loses parent nuance | Use when exploration is noisy |
| Fork sub (inherit thread) | Needs parent history | Pollution / recursion risk | No further delegate; narrow tools |
| Deterministic workflow | Auditability | Brittleness | Need flexible recovery mid-stage |
| Unbounded autonomy | "Magic" demos | Runaways | Always add caps in production |

## Behavior under stress

- **Runaway loops:** same tool/error forever. *Mitigate:* max steps, identical
  failure circuit, escalate to user.
- **Premature stop:** claims done without evidence. *Mitigate:* checklist /
  verifier step; require receipt of success criteria.
- **Handoff amnesia:** worker loses constraints. *Mitigate:* structured
  handoff packet (goal, constraints, artifacts, budget left).
- **Parallel races:** conflicting writes. *Mitigate:* serialise mutations;
  parallelise only reads / isolated workspaces.
- **Supervisor bottleneck:** all traffic through one fat prompt. *Mitigate:*
  thin router; workers hold domain context.
- **Permission leak via subagents:** child inherits or widens host rights.
  *Mitigate:* fix **delegation scope at spawn**; never allow session self-upgrade.
- **Multi-agent cycles:** A calls B calls A. *Mitigate:* call-chain DFS reject +
  depth/rate caps; degrade to single agent or HITL.
- **Handoff prose amnesia:** constraints lost in narrative. *Mitigate:* structured
  packet (status/summary/evidence/next/blocker + cwd/budget/permissions).
- **Subagent dumps raw tool output** into parent. *Mitigate:* summary-only returns;
  large artifacts stay in shared workspace paths.
- **Fake done / self-eval:** model grades its own work. *Mitigate:* independent
  evaluator + evidence gate; receipts required before "done".
- **Audit mixed into implement:** review pass mutates prod. *Mitigate:* audit
  read-only; implement loop separate; HITL at contract boundaries.
- **Steering mid tool-batch:** breaks tool_call/result pairing. *Mitigate:* separate
  content vs schedule channels; inject steering only after batch commit.
- **Recursive re-delegate:** fork children spawn more children. *Mitigate:* forbid
  further delegation on forked/context-inheriting children.

**Monitor:** steps/task, loop abort rate, handoff count, time-to-done,
success vs "gave up", $ per successful task.

## How to apply

1. Write an explicit **done** predicate and **abort** predicates.
2. Start from a single loop + tool caps; measure failure modes.
3. Add plan or specialists only for measured pain (not fashion).
4. Define handoff schema if multi-agent; share budget/permission context.
5. Wire HITL pause points to permissions risk tiers.
6. Provider notes → `references/providers/<server|local>.md`.
7. Decision table in the answer.

## Dos and don'ts

**Do**
- Set hard caps: steps, wall clock, tokens, $ .
- Escalate to the user with a clear question when stuck.
- Keep orchestration logic in code where possible (not only prompt).
- Log every transition for replay (`cn-agent-observability-evals`).

**Don't**
- Don't spawn agents for every noun in the prompt.
- Don't allow infinite retries on the same failing tool call.
- Don't hide stop conditions only inside model instructions.
- Don't parallelise conflicting writers.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Median steps to success | Loop vs workflow |
| Stuck / abort rate | Need planner / human |
| Handoff failure rate | Multi-agent cost |
| Parallel speedup | Worth the race complexity |
| $/successful task | Collapse agents if inflated |

## Choosing a provider

Default generic. Hosted job runners vs IDE agents → provider notes.

## Related building blocks

- `cn-agent-tool-protocol` — *what* the loop may call
- `cn-agent-permissions-sandbox` — *pause* for approval
- `cn-agent-memory-context` — *what* survives across steps
- `cn-agent-runtime-cost` — *budgets* the loop
- `cn-agent-observability-evals` — *measures* success rates
- `cn-agent-typed-judgment` — *hooks* stop/stuck/focus grey zones
- `cn-agent-run-lifecycle` — *delivers* pause/resume around HITL

## References

- `references/providers/generic.md`
- `references/providers/server.md`
- `references/providers/local.md`
- `references/deep-dive.md`
