# cn-skillware — 介绍

[English](../../../en/modules/skillware/README.md) · [模块索引](../README.md) · [高级](./advanced.md) · [架构](./architecture.md)

**生产级 Skill 产品（Skillware）** 设计 pack：像设计 Web/App 一样设计可安装、可配置、可验证的 skill/agent **产品壳**。

**不是** Anthropic `skill-creator` 玩具脚手架；**不是**本仓 distill/维护协议；**不是** `cn-agent`（应用内工具/记忆）或 `cn-ai-dev`（用 agent 改业务代码）。

## 何时用

- 要做可安装 skill/agent **产品**：运行时表面、确定性门禁、产物真相源、配置分层、打包宿主  
- 对标 ECC / boss / BMAD 量级，而不是只写一篇 SKILL.md  

## 入口

| 类型 | 名 |
|------|----|
| Skill | `cn-skillware-design` |
| Command | `/design-skillware` |
| Agent | `cn-skillware-orchestrator` |

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-skillware
claude --plugin-dir ./packs/cn-skillware
```

设计理念：[philosophy](../../../../packs/cn-skillware/docs/philosophy.md)。用户指南：[GUIDE](../../../../packs/cn-skillware/docs/GUIDE.md)（[特性](../../../../packs/cn-skillware/docs/guide/features.md) · [配置](../../../../packs/cn-skillware/docs/guide/config-overlay.md) · [定稿→MVP](../../../../packs/cn-skillware/docs/guide/from-design-to-mvp.md) · [高级](../../../../packs/cn-skillware/docs/guide/advanced.md)）

## 定稿案例

| 材料 | 路径 |
|------|------|
| A 股个股研究 | [a-share-individual-research.md](../../../../packs/cn-skillware/docs/design/a-share-individual-research.md) |
| A 股权益研究 | [a-share-equity-research.md](../../../../packs/cn-skillware/docs/design/a-share-equity-research.md) |
| boss pipeline smoke | [boss-pipeline-smoke.md](../../../../packs/cn-skillware/docs/design/boss-pipeline-smoke.md) |
| **落地可跑样例** | [simples/ashare-research](../../../../simples/ashare-research/) · [usage](../../../../simples/ashare-research/docs/usage.md) |

旅程：[ashare-skillware](../../journeys/ashare-skillware.md)
