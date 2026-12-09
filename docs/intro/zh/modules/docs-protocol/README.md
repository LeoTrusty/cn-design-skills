# cn-docs-protocol

[English](../../../en/modules/docs-protocol/README.md) · [模块索引](../README.md) · [Stewards 总览](../../stewards.md)

> **真源在 steward，不在本页。** 分层 / 升格 / 预算见 [`SKILL.md`](../../../../../stewards/cn-docs-protocol/SKILL.md)；本页只讲背景、何时用、去哪开口。

## 背景

AI coding 仓很容易「文档越写越多」：README 变百科、草稿当协议、Agent 开场灌全仓 md，假完成与双写一起涨。  
业务 JTBD、skill 壳定稿、改代码实现环——各自有 pack；**受管 md 怎么分层、什么能进默认读集、预算怎么砍**，需要单独的治理面。

`cn-docs-protocol` 管的是这件事：成功标准是 **读集变小、假完成变少**——不是文档覆盖率。

## 用途

- 给受管 md 打 tier（standing / protocol / unmanaged…），按升格四条件提案
- 配最小路径表（含 `.steward/docs.toml`）、跑 scaffold / 预算机检
- 按改动意图给 Changing→Read，避免开场灌 artifact / intro / 全 protocol
- 定目标仓 **规范术语**怎么养（准入/拒收/防膨胀；词条正文在仓内 glossary，不在 steward）

本仓的 `docs/intro/**` 刻意标成 **unmanaged**：给人看的介绍可以存在，但默认不进 Agent 协议读集。

## 何时用

- 新仓 docs 脚手架、人手 md 要不要升格、协议面太胖要 optimize  
- 自定义 review 目录、怀疑「这篇该不该当 protocol」  
- 维护仓发布面（intro / README / MAP / `.steward`）时的政策入口  

**不要**用它：域架构定稿 → 对应 `cn-*-design`；业务产品 framing → [`cn-product`](../product/)；skill 产品壳 → [`cn-skillware`](../skillware/)；日常改代码环 → `cn-ai-dev`（它只消费本面的路径约定）。

## 去哪读

| 读什么 | 路径 |
|--------|------|
| **入口** | [`SKILL.md`](../../../../../stewards/cn-docs-protocol/SKILL.md) |
| **轻开口** | [scenarios.md](../../../../../stewards/cn-docs-protocol/docs/scenarios.md) |
| 本仓路径闸 | [`.steward/docs.toml`](../../../../../.steward/docs.toml) |
| 目录总表 | [`stewards/README.md`](../../../../../stewards/README.md) |

入口 skill：`cn-docs-protocol`（steward，**不是**可安装域 pack）。
