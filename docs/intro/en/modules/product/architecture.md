# cn-product — architecture

[中文](../../../zh/modules/product/architecture.md) · [intro](./README.md) · [advanced](./advanced.md)

```mermaid
flowchart LR
  Intent[Intent] --> PD[cn-product-design]
  PD --> H[handoff]
  H --> FE[frontend]
  H --> BE[backend]
  H --> MO[mobile]
  H --> AG[agent]
  H --> DL[delivery]
```

Render: `cn-product-framing-diagram`. Prompt: [simple_prompt.md](../../../../../packs/cn-product/docs/design/simple_prompt.md)
