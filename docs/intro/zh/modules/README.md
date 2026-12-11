# 子模块文档

[English](../../en/modules/README.md) · [中文索引](../README.md)

除 **cn-ai-dev**（工程变更工作流，见 [packs.md](../packs.md)）外，每个可组合设计域在此有独立目录。  
**已有 pack 对外面的模块（如 skillware）只放链接桩**；正文在 `packs/<name>/docs/`。

**Stewards** 不是可安装域 pack，但给人看的介绍也放在本目录（`tool-framing` / `docs-protocol` / `tech-explore`）：只写背景与何时用，细则链回 `stewards/`。总览 → [../stewards.md](../stewards.md)。

| 目录 | 内容 |
|------|------|
| `README.md` | 介绍或指向 pack GUIDE / steward SKILL 的桩 |
| `advanced.md` | 高级用法，或 pack `guide/advanced` 桩（steward 模块可不设） |
| `architecture.md` | 架构图，或 pack `architecture` 桩（steward 模块可不设） |

| 模块 | 介绍 | 高级 | 架构 |
|------|------|------|------|
| product | [介绍](./product/) | [高级](./product/advanced.md) | [架构](./product/architecture.md) |
| frontend | [介绍→GUIDE 桩](./frontend/) | [高级桩](./frontend/advanced.md) | [架构桩](./frontend/architecture.md) |
| mobile | [介绍→GUIDE 桩](./mobile/) | [高级桩](./mobile/advanced.md) | [架构桩](./mobile/architecture.md) |
| agent | [介绍→GUIDE 桩](./agent/) | [高级桩](./agent/advanced.md) | [架构桩](./agent/architecture.md) |
| backend | [介绍→GUIDE 桩](./backend/) | [高级桩](./backend/advanced.md) | [架构桩](./backend/architecture.md) |
| delivery | [介绍](./delivery/) | [高级](./delivery/advanced.md) | [架构](./delivery/architecture.md) |
| skillware | [介绍→GUIDE 桩](./skillware/) | [高级桩](./skillware/advanced.md) | [架构桩](./skillware/architecture.md) |
| tool-framing（steward） | [介绍](./tool-framing/) | — | — |
| docs-protocol（steward） | [介绍](./docs-protocol/) | — | — |
| tech-explore（steward） | [介绍](./tech-explore/) | — | — |

跨模块怎么串 → [组合用法](../composition.md)  
面试 / 资深路径 → [senior-path.md](../senior-path.md)
