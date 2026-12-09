# cn-tool-framing

[English](../../../en/modules/tool-framing/README.md) · [模块索引](../README.md) · [Stewards 总览](../../stewards.md)

> **真源在 steward，不在本页。** 细则与短环见 [`SKILL.md`](../../../../../stewards/cn-tool-framing/SKILL.md)；本页只讲背景、何时用、去哪开口。

## 背景

开工一个「给开发者 / Agent 用的工具」时，最容易卡在形态：要做 CLI、MCP、可安装 skill、companion、hook，还是先塞进某个宿主插件？  
还没定主类就冲进 `cn-skillware` 写 Surface / overlay，或误用 `cn-product` 去编付费漏斗——都会偏航。

`cn-tool-framing` 就是这块的 **开工切刀**：停在「做什么 / 为什么 / 交给谁」，不写 skill 壳怎么搭。

## 用途

- 把轻意图收成 **一个 primary class** + MVP（2–4）+ 具名不做（OOS）
- 默认双件套：先给人读的决策摘要，再给下游的 locked handoff 表
- 需要时再交接 `cn-skillware-design`（或其它编排器）

## 何时用

- 「我想做个工具 / Agent 能力」，但 CLI vs MCP vs skill 还没定  
- 已倾向做 skill，但想先确认主类、切刀和 handoff 目标  

**不要**用它：业务 App / 市场机会 / JTBD → [`cn-product`](../product/)；已明确「做 skill 产品壳」且主类已定 → [`cn-skillware`](../skillware/)。

## 去哪读

| 读什么 | 路径 |
|--------|------|
| **入口** | [`SKILL.md`](../../../../../stewards/cn-tool-framing/SKILL.md) |
| **轻开口** | [scenarios.md](../../../../../stewards/cn-tool-framing/docs/scenarios.md) |
| 目录总表 | [`stewards/README.md`](../../../../../stewards/README.md) |

入口 skill：`cn-tool-framing`（steward，**不是**可安装域 pack）。
