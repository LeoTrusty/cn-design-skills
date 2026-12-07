# cn-agent — 架构图

[English](../../../en/modules/agent/architecture.md) · [介绍](./README.md) · [高级](./advanced.md)

```mermaid
flowchart TB
  O[cn-agent-design]
  O --> Sc[requirements-scoping]
  O --> T[tool-protocol / prompt-channels]
  O --> M[memory-context / retrieval]
  O --> Or[orchestration / run-lifecycle]
  O --> J[typed-judgment]
  O --> P[permissions-sandbox]
  O --> C[runtime-cost / observability-evals]
  O --> A[architecture-diagram]
```

```mermaid
flowchart LR
  AG[cn-agent<br/>应用内协议] -.-> SW[cn-skillware<br/>产品壳]
  AG -.-> AID[cn-ai-dev<br/>改代码工作流]
  AG -.-> UI[cn-frontend / mobile]
```

渲染：`cn-agent-architecture-diagram`。
