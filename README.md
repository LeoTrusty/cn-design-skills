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

**背景：** 每个 pack 是可单独安装的**域插件**：把模糊意图收成该域的可落盘定稿（预算、决策表、故障表），而不是背网红架构图。日常故事多是 product handoff → FE/BE/… → delivery；要做可安装 skill 产品走 skillware；人少介入改代码走 ai-dev。横切的工具形态 / docs 治理 → 下表 **Stewards**，别塞进业务 pack。

| Pack | 入口 | 背景 / 理念 | 文档 |
|------|------|-------------|------|
| product | `cn-product-design` | 范围未定就写路由/QPS → 先薄 PRD + MVP/拒做 + handoff · [philosophy](./packs/cn-product/docs/philosophy.md) | [modules/product](./docs/intro/zh/modules/product/) |
| frontend | `cn-frontend-design` | Web/SEO/BFF 易空谈框架 → 预算逼架构（CWV/状态/取数）· [philosophy](./packs/cn-frontend/docs/philosophy.md) | **[GUIDE](./packs/cn-frontend/docs/GUIDE.md)**（[桩](./docs/intro/zh/modules/frontend/)） |
| mobile | `cn-mobile-design` | App/离线/跨端易堆平台细节 → 冷启、包体积、离线与平台矩阵先定 | **[GUIDE](./packs/cn-mobile/docs/GUIDE.md)**（[桩](./docs/intro/zh/modules/mobile/)） |
| agent | `cn-agent-design` | 工具 Agent 易只聊模型 → 工具/记忆/权限/成本与失败态 | **[GUIDE](./packs/cn-agent/docs/GUIDE.md)**（[桩](./docs/intro/zh/modules/agent/)） |
| backend | `cn-backend-design` | 「高并发」空话 → 换成 QPS/一致性/故障模式 · [philosophy](./packs/cn-backend/docs/philosophy.md) | **[GUIDE](./packs/cn-backend/docs/GUIDE.md)**（[桩](./docs/intro/zh/modules/backend/)） |
| delivery | `cn-delivery-design` | 只会「上 CI」→ 流水线、发布、回滚与可测交付 | [modules/delivery](./docs/intro/zh/modules/delivery/) |
| skillware | `cn-skillware-design` | 玩具单文件 SKILL → 生产级壳（脚本闸/配置三分/宿主矩阵）· [philosophy](./packs/cn-skillware/docs/philosophy.md) | **[GUIDE](./packs/cn-skillware/docs/GUIDE.md)**（仓级仅[链接桩](./docs/intro/zh/modules/skillware/)） |
| ai-dev | `cn-ai-dev-design` | Agent 乱改代码无闸 → 可逆自治 / 不可逆人闸 / 证据停在 ready-for-PR · [philosophy](./packs/cn-ai-dev/docs/philosophy.md) | [pack README](./packs/cn-ai-dev/README.md)（无 modules 专页） |

一览表：[docs/intro/zh/packs.md](./docs/intro/zh/packs.md) · 概念：[concepts](./docs/intro/zh/concepts.md) · 组合：[composition](./docs/intro/zh/composition.md)

---

## Stewards → 子模块文档

**背景：** 上表 Packs 管的是「做产品 / 前后端 / skill 壳 / 改代码」等**域定稿**。还有横切问题不该塞进某个业务 pack——工具主类还没定（CLI vs MCP vs skill）、仓里受管文档怎么分层/升格/砍读集、以及技术要求要先多源发散摸 landscape。这些放在 `stewards/`：与 packs **平级**、可蒸馏，但**不能**当域插件单独安装；也不是业务 JTBD，也不是 skill 壳定稿。

总览 → [docs/intro/zh/stewards.md](./docs/intro/zh/stewards.md) · [`stewards/README.md`](./stewards/README.md)

| Steward | 入口 | 背景 / 管什么 | 文档 |
|---------|------|---------------|------|
| tool-framing | `cn-tool-framing` | 工具形态未定就冲进 skillware / 误用 product → 先切主类 + MVP/OOS + handoff | [modules/tool-framing](./docs/intro/zh/modules/tool-framing/) · [`SKILL`](./stewards/cn-tool-framing/SKILL.md) |
| docs-protocol | `cn-docs-protocol` | 文档越写越多、草稿当协议、Agent 灌全仓 → 分层 / 升格 / 预算 / 路径闸 | [modules/docs-protocol](./docs/intro/zh/modules/docs-protocol/) · [`SKILL`](./stewards/cn-docs-protocol/SKILL.md) |
| tech-explore | `cn-tech-explore` | 技术要求要先多源摸选项图，不是单文深读或立刻写码 → LandscapeBrief 即停 | [modules/tech-explore](./docs/intro/zh/modules/tech-explore/) · [`SKILL`](./stewards/cn-tech-explore/SKILL.md) |

---

## 仓库结构

改本仓的 Agent 读 **[AGENTS.md](./AGENTS.md)**（布局边界 + 硬规矩）；人读目录树也可从该文件「布局」表起步。

| 路径 | 是什么 |
|------|--------|
| `packs/cn-*` | 可安装域插件（Packs 表） |
| `stewards/cn-*` | 家族治理面（Stewards 表；**非 pack**） |
| `docs/intro/{zh,en}/` | 给人看的仓级介绍（双语） |
| `.steward/` | docs 路径闸（`docs.toml`）；explore 配置（`explore.toml` + `explore/`） |

---

## GitHub Topics / About

`agent-skills` · `cursor` · `claude-code` · `system-design` · `software-architecture` · `frontend` · `backend` · `devops` · `ai-agents` · `react` · `nextjs`

Description:  
`Composable system design skills for AI coding agents (Cursor / Claude) — interview-distilled blocks across product, frontend, backend, agent, delivery, skillware`

---

## License

[MIT](./LICENSE) · 成熟度见 [docs/intro/zh/packs.md](./docs/intro/zh/packs.md)
