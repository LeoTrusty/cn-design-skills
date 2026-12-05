# Provider — DeepSeek Harness–style runtimes

Map generic lifecycle primitives onto DSH-like stacks (Cordis plugins, session
event log, profile/bundle/patch). Prefer the generic skill first.

| Generic | Typical DSH-shaped mapping |
|---------|----------------------------|
| Append-only session log | Session event stream; projections for model/UI |
| model-visible ⇔ logged | Core invariant in session chapter |
| Turn / Step | agent-loop turn with pre-step / turn-stopping hooks |
| HITL / ask-user | Human plane orthogonal to loop; result as tool event |
| Fork | Boundary event + shared prefix; no deep-copy of history |
| Config overlay | Profile → Bundle → patch overlays; **replace-by-id**, not deep merge |
| Continuable subagent | Durable child session + control tools (send/list) |
| Jobs | Background tasks bound to owner session; cancel on destroy |

Do not treat “can edit harness plugins” as recursive self-improvement — still
need versioning, evals, rollback, and human approval (`cn-agent-scaling-evolution`).
