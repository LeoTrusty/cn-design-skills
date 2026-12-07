# cn-product — 高级用法

[English](../../../en/modules/product/advanced.md) · [介绍](./README.md) · [架构](./architecture.md)

## 与其他 pack 组合

```text
cn-product-design
  └─ cn-product-handoff → 声明目标：cn-frontend-design | cn-backend-design | …
```

- Handoff 产出应能被目标编排器的 Clarify **直接消费**（问题、指标、MVP、拒做、旅程空/错/拒）。  
- 可对 **多个** 架构 pack 各出一份 handoff（同一产品故事，不同边界）。  
- 后续改 settled 定稿：product 侧改切刀须同步下游 Decision delta，或显式 supersede。

详见 [组合用法](../../composition.md)。

## 内置 Gherkin

`cn-product-gherkin` 写的是 **声明式 Feature**（规则与关键例子），不是 Cucumber/step 套件。给实现 / QA 对齐「说清楚」，不替代 `cn-ai-dev` 的实现环。

## 常见陷阱

| 陷阱 | 正确做法 |
|------|----------|
| 在 product 会话写微服务拆分 | handoff 给 `cn-backend-design` |
| 用 PRD 长文代替 MVP 切刀 | 强制 2–4 MVP + 具名拒做 |
| 架构会话默默发明范围 | 先跑 product 或显式标假设并记入定稿 |

## 状态

`0.1.0` scaffold — 骨架可用；正文仍可由 `cn-skill-distill` 加深。
