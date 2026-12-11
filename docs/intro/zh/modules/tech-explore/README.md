# cn-tech-explore

[English](../../../en/modules/tech-explore/README.md) · [模块索引](../README.md) · [Stewards 总览](../../stewards.md)

> **真源在 steward，不在本页。** 短环与合同见 [`SKILL.md`](../../../../../stewards/cn-tech-explore/SKILL.md)；本页只讲背景、何时用、去哪开口。

## 背景

技术要求刚落地时，常见偏航是：只深读一篇博文就当真、对着单个 OSS 就开写，或把「摸选项」和「可证伪可行性 / 升格文档 / 写主码」糊成一条流水线。

`cn-tech-explore` 管的是 **多源发散 landscape**：本地文章、本地 OSS 绝对路径清单、网络种子（默认 awesome）→ 写出 LandscapeBrief 到 `.steward/explore/out` **即停**。

## 用途

- 按技术要求抽发散轴，扫 local + network 候选图（有上限）
- 配置走 `.steward/explore.toml`（缺则 resolve **ensure 创建**；不是 docs Scaffold gap）
- 产物过结构 checker 后再称 done；不 Adopt、不写主码

## 何时用

- 「先摸清有哪些常见选项 / 栈 / 搭法」，还不到选一家写码  
- 对照盘上几个 OSS 绝对路径做许可/可嵌入等轴发散  

**不要**用它：单文能否进主仓 / promote → `cn-ai-dev-research`；笔记升格 protocol → `cn-docs-protocol`；直接实现封装 → `cn-ai-dev-*`。

## 去哪读

| 读什么 | 路径 |
|--------|------|
| **入口** | [`SKILL.md`](../../../../../stewards/cn-tech-explore/SKILL.md) |
| **轻开口** | [scenarios.md](../../../../../stewards/cn-tech-explore/docs/scenarios.md) |
| 本仓 explore 配置 | [`.steward/explore.toml`](../../../../../.steward/explore.toml) |
| 目录总表 | [`stewards/README.md`](../../../../../stewards/README.md) |

入口 skill：`cn-tech-explore`（steward，**不是**可安装域 pack）。
