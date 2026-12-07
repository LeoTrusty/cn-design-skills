# cn-delivery — architecture

[中文](../../../zh/modules/delivery/architecture.md) · [intro](./README.md)

```mermaid
flowchart LR
  App[App designs] --> DL[cn-delivery-design]
  DL --> Env[dev → staging → prod]
```

Blocks: dora-budget · env-promotion · ci-gates · release · iac · secrets · rollback · progressive · observability · architecture-diagram.
