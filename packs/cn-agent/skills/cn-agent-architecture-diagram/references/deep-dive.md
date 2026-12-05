# Deep dive — architecture diagram

## Mermaid starter (control loop)

```mermaid
flowchart LR
  U[User] -->|goal| O[Orchestrator]
  O -->|prompt| M[Model]
  M -->|tool call| O
  O -->|authorize| P[Policy]
  P -->|allow| X[Executor / Sandbox]
  X -->|receipt| O
  O -->|ask / result| U
```

## Trust view essentials

- Host policy node between model and executor
- Vault / credentials not inside the model box
- Untrusted data labeled on tool results and web

## Common review comments to preempt

- "Where is abort/budget?"
- "Who can hit prod?"
- "Is MCP inside or outside the trust boundary?"
- "Where do we log trajectories?"
