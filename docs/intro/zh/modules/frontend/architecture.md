# cn-frontend — 架构图

[English](../../../en/modules/frontend/architecture.md) · [介绍](./README.md) · [高级](./advanced.md)

## 域内组合（编排器 → 积木）

```mermaid
flowchart TB
  O[cn-frontend-design]
  O --> S[requirements-scoping / ux-budget]
  O --> R[routing / view-composition]
  O --> St[client-state / server-state]
  O --> D[data-fetching]
  O --> P[rendering-perf / error-ux]
  O --> G[scaling-evolution]
  O --> A[architecture-diagram]
```

## 与 Backend / Mobile 边界

```mermaid
flowchart LR
  FE[cn-fe-data-fetching<br/>BFF 塑形] -.->|链接契约| BE[cn-backend-api-design]
  FE -.->|原则镜像| MO[cn-mobile-networking]
```

定稿中的可视化：会话内 invoke `cn-fe-architecture-diagram`。  
工作示例结构见 [xiandaojia-consumer-shop.md](../../../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md)。
