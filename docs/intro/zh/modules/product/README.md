# cn-product — 介绍

[English](../../../en/modules/product/README.md) · [模块索引](../README.md) · [高级](./advanced.md) · [架构](./architecture.md)

**薄**产品发现 / 定范围 pack：把模糊意图收成可 handoff 的问题、假设、旅程、MVP 与成功指标。理念：[philosophy](../../../../../packs/cn-product/docs/philosophy.md)。

## 何时用

- 还不知道做不做、切哪 2–4 个 MVP、拒做什么  
- 需要给前端 / 后端 / 移动 / Agent 一份 **Clarify 输入**，而不是在架构会话里发明产品范围  

**不要**用它写路由、BFF、QPS、流水线——那些分别归其他 pack。

## 入口

| 类型 | 名 |
|------|----|
| Skill | `cn-product-design` |
| Command | `/design-product` |
| Agent | `cn-product-orchestrator` |

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-product
```

## 积木（摘要）

`cn-product-problem-framing` · `hypothesis-register` · `outcome-metrics` · `journey-priority` · `mvp-cut` · `example-mapping` · `gherkin` · **`handoff`** · `roadmap-evolution` · `framing-diagram`

完整表：[pack README](../../../../../packs/cn-product/README.md)

## 定稿 / 提示词

| 材料 | 路径 |
|------|------|
| 提示词样例 | [simple_prompt.md](../../../../../packs/cn-product/docs/design/simple_prompt.md) |
| 设计目录 | [packs/cn-product/docs/design/](../../../../../packs/cn-product/docs/design/) |

端到端：产品定范围是 [鲜到家旅程](../../journeys/xiandaojia.md) 的第一步。
