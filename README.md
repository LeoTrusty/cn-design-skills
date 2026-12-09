# cn-design-skills

**AI 编码代理用的可组合设计技能包** — 蒸馏大量系统设计 / 面试题语料，让 [Cursor](https://cursor.com) / [Claude Code](https://claude.ai/code) 等 Agent **按资深工程师推理环出定稿**，而不是背网红架构图。

覆盖：**产品定范围 → 前端 / 移动 / Agent / 后端 → 交付 → Skillware（生产级 skill 产品）**；另有 **ai-dev**（改代码工作流，无独立 modules 文档页）。

> [English README](./README.en.md) · **[完整文档](./docs/README.md)**（[中文](./docs/intro/zh/README.md) · [English](./docs/intro/en/README.md)）

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Docs](https://img.shields.io/badge/docs-zh%20%7C%20en-informational)](./docs/README.md)
[![Packs](https://img.shields.io/badge/packs-8-informational)](./docs/intro/zh/packs.md)

---

## 30 秒

| 你是… | 你会得到… |
|--------|-----------|
| 用 AI 做产品 / 架构的人 | 一句话提示 → **可落盘定稿**（预算、接口表、故障表） |
| 备系统设计面试 / 想练资深手感 | **[资深路径](./docs/intro/zh/senior-path.md)** + 各 pack `docs/design/` 案例 |
| 要串多个域 | **[组合用法](./docs/intro/zh/composition.md)**（product handoff → FE/BE/…） |
| 维护技能库的人 | 家族契约 + distill + 定稿审阅（防静默翻盘） |

**不是** system-design 抄答案集。**是** 方法 + 积木路由 + 可组合 pack。

---

## 专家级怎么写（各 pack 理念）

每个域的「资深」不靠堆名词，靠可检验的力。已写理念的 pack：

| Pack | 一句话 | 理念全文 |
|------|--------|----------|
| **product** | 薄 PRD：无方案问题句 + MVP 2–4 + 具名拒做 + 空/错/拒；handoff 给架构，不写路由/QPS | [philosophy](./packs/cn-product/docs/philosophy.md) |
| **frontend** | 预算逼架构：LCP/INP 有数字；状态三分；取数要目录+交互图；性能按测量修，不按 `memo` 墙纸 | [philosophy](./packs/cn-frontend/docs/philosophy.md) |
| **backend** | 数字与失败模式：先把「高并发」换成 QPS/读写比；权衡三列；假定部件会坏；约束变了只重画一块 | [philosophy](./packs/cn-backend/docs/philosophy.md) |
| **skillware** | 非玩具 skill 壳：脚本否决假完成；配置三分可升级；产物≠配置；宿主矩阵诚实 | [philosophy](./packs/cn-skillware/docs/philosophy.md) |
| **ai-dev** | 人少介入改代码：可逆自治、不可逆人闸；瘦上下文；命令级证据；停在 ready-for-PR。下一步：[扩展外围并落地](./packs/cn-ai-dev/docs/landing-roadmap.md) | [philosophy](./packs/cn-ai-dev/docs/philosophy.md) |

跨 pack 怎么串 → [组合用法](./docs/intro/zh/composition.md)。mobile / agent / delivery 理念文待补；先看 [packs 一览](./docs/intro/zh/packs.md) 与各 modules。

---

## 安装（复制）

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-frontend
# 其他：packs/cn-product | cn-backend | cn-mobile | cn-agent | cn-delivery | cn-skillware | cn-ai-dev
```

```bash
git clone git@github.com:LeoTrusty/cn-design-skills.git
claude --plugin-dir ./packs/cn-frontend
```

- 提示词 → **[快速开始](./docs/intro/zh/getting-started.md)**  
- 跨 pack 故事 → **[鲜到家](./docs/intro/zh/journeys/xiandaojia.md)** · **[A 股 Skillware](./docs/intro/zh/journeys/ashare-skillware.md)**  
- 子模块深读 → **[docs/intro/zh/modules/](./docs/intro/zh/modules/README.md)**

---

## Packs → 子模块文档

| Pack | 入口 | 理念 | 文档 |
|------|------|------|------|
| product | `cn-product-design` | [philosophy](./packs/cn-product/docs/philosophy.md) | [modules/product](./docs/intro/zh/modules/product/) |
| frontend | `cn-frontend-design` | [philosophy](./packs/cn-frontend/docs/philosophy.md) | **[GUIDE](./packs/cn-frontend/docs/GUIDE.md)**（[桩](./docs/intro/zh/modules/frontend/)） |
| mobile | `cn-mobile-design` | — | **[GUIDE](./packs/cn-mobile/docs/GUIDE.md)**（[桩](./docs/intro/zh/modules/mobile/)） |
| agent | `cn-agent-design` | — | **[GUIDE](./packs/cn-agent/docs/GUIDE.md)**（[桩](./docs/intro/zh/modules/agent/)） |
| backend | `cn-backend-design` | [philosophy](./packs/cn-backend/docs/philosophy.md) | **[GUIDE](./packs/cn-backend/docs/GUIDE.md)**（[桩](./docs/intro/zh/modules/backend/)） |
| delivery | `cn-delivery-design` | — | [modules/delivery](./docs/intro/zh/modules/delivery/) |
| skillware | `cn-skillware-design` | [philosophy](./packs/cn-skillware/docs/philosophy.md) | **[GUIDE](./packs/cn-skillware/docs/GUIDE.md)**（仓级仅[链接桩](./docs/intro/zh/modules/skillware/)） |
| ai-dev | `cn-ai-dev-design` | [philosophy](./packs/cn-ai-dev/docs/philosophy.md) | [pack README](./packs/cn-ai-dev/README.md)（无 modules 专页） |

一览表：[docs/intro/zh/packs.md](./docs/intro/zh/packs.md) · 概念：[concepts](./docs/intro/zh/concepts.md)

---

## 仓库结构

改本仓的 Agent 读 **[AGENTS.md](./AGENTS.md)**（布局边界 + 硬规矩）；人读目录树也可从该文件「布局」表起步。

| 路径 | 是什么 |
|------|--------|
| `packs/cn-*` | 可安装域插件（上表） |
| `stewards/cn-*` | 家族治理面（**非 pack**）：工具 framing + 受管 docs |
| `docs/intro/{zh,en}/` | 给人看的仓级介绍（双语） |
| `.steward/` | docs 路径闸（`docs.toml`） |

**Stewards：** [`stewards/README.md`](./stewards/README.md) · 介绍 [docs/intro/zh/stewards.md](./docs/intro/zh/stewards.md) — 现有 `cn-tool-framing`、`cn-docs-protocol`。

---

## GitHub Topics / About

`agent-skills` · `cursor` · `claude-code` · `system-design` · `software-architecture` · `frontend` · `backend` · `devops` · `ai-agents` · `react` · `nextjs`

Description:  
`Composable system design skills for AI coding agents (Cursor / Claude) — interview-distilled blocks across product, frontend, backend, agent, delivery, skillware`

---

## License

[MIT](./LICENSE) · 成熟度见 [docs/intro/zh/packs.md](./docs/intro/zh/packs.md)
