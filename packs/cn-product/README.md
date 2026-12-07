# cn-product-skills

**薄**产品发现 / 定范围 pack。把模糊意图收成可 handoff 的问题、假设、旅程优先级、MVP 切刀与成功指标；**不**写路由/BFF/QPS/流水线。

**设计理念（薄 PRD / handoff）：** [docs/philosophy.md](./docs/philosophy.md)。

**状态：** `0.1.0` scaffold — 编排器与少积木骨架已落；正文待 `cn-skill-distill` 加深。

## Install

```bash
npx skills add ./packs/cn-product
claude --plugin-dir ./packs/cn-product
```

## Entry

- Skill: `cn-product-design`
- Command: `/design-product`
- Agent: `cn-product-orchestrator`

## Building blocks

| Skill | Role |
|-------|------|
| `cn-product-design` | Orchestrator（薄） |
| `cn-product-problem-framing` | Method |
| `cn-product-hypothesis-register` | Method |
| `cn-product-outcome-metrics` | Method / quantify |
| `cn-product-journey-priority` | Method |
| `cn-product-mvp-cut` | Method |
| `cn-product-example-mapping` | Method — rules / key examples (discovery) |
| `cn-product-gherkin` | Method — built-in declarative Feature formulat |
| `cn-product-handoff` | Method → `cn-*-design` |
| `cn-product-roadmap-evolution` | Method |
| `cn-product-framing-diagram` | Render |

## Ownership 边界

- 产出是各 `cn-*-design` 的 **Clarify 输入**，不是架构定稿。
- UI/状态/API/交付深写 → 对应 frontend / mobile / backend / delivery / agent。
- 不做完整 PRD 模板学、增长黑客工具墙。
