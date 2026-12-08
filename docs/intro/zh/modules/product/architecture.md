# cn-product — 架构图

[English](../../../en/modules/product/architecture.md) · [介绍](./README.md) · [高级](./advanced.md)

## 在家族中的位置

```mermaid
flowchart LR
  Intent[模糊意图] --> PD[cn-product-design]
  PD --> H[cn-product-handoff]
  H --> FE[cn-frontend-design]
  H --> BE[cn-backend-design]
  H --> MO[cn-mobile-design]
  H --> AG[cn-agent-design]
  H --> DL[cn-delivery-design]
```

## Pack 内积木

```mermaid
flowchart TB
  O[cn-product-design] --> F[problem-framing]
  O --> Hy[hypothesis-register]
  O --> M[outcome-metrics]
  O --> J[journey-priority]
  O --> C[mvp-cut]
  O --> E[example-mapping / gherkin]
  O --> Hd[handoff]
  O --> R[roadmap-evolution]
  O --> D[framing-diagram]
```

渲染积木：`cn-product-framing-diagram`。  
案例入口：[simple_prompt.md](../../../../../packs/cn-product/docs/design/simple_prompt.md)
