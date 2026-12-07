# cn-design-skills

**AI 编码代理用的可组合设计技能包** — 让 [Cursor](https://cursor.com) / [Claude Code](https://claude.ai/code) 等 Agent **按推理环做架构设计**，而不是背网红架构图。

覆盖：**产品定范围 → 前端 / 移动 / Agent / 后端 → 交付（CI/CD）→ AI 工程工作流（ai-dev）→ Skillware（生产级 skill 产品）**。

> [English README](./README.en.md) · **[完整文档 / Docs](./docs/README.md)**（[中文](./docs/zh/README.md) · [English](./docs/en/README.md)）

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Docs](https://img.shields.io/badge/docs-zh%20%7C%20en-informational)](./docs/README.md)
[![Packs](https://img.shields.io/badge/packs-8-informational)](./docs/zh/packs.md)

---

## 30 秒

| 你是… | 你会得到… |
|--------|-----------|
| 用 AI 写产品的人 | 一句话提示 → **可落盘定稿**（预算、接口表、故障表） |
| 讨厌模板答案的人 | **澄清 → 量化 → 积木 → 权衡 → 压测 → 何时改** |
| 维护技能库的人 | 家族契约 + distill + 定稿审阅（防静默翻盘） |

**不是** system-design 抄答案集。**是** 给 Agent 的方法 + 积木路由。

---

## 安装（复制）

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-frontend
# 其他 pack：改 path 为 packs/cn-product | cn-backend | cn-mobile | cn-agent | cn-delivery | cn-ai-dev | cn-skillware
```

```bash
git clone git@github.com:LeoTrusty/cn-design-skills.git
claude --plugin-dir ./packs/cn-frontend
```

提示词与逐步说明 → **[快速开始](./docs/zh/getting-started.md)**  
端到端案例 → **[鲜到家](./docs/zh/examples/xiandaojia.md)**

---

## Packs

| Pack | 入口 skill | 文档 |
|------|------------|------|
| product | `cn-product-design` | [说明](./docs/zh/packs.md) · [pack README](./packs/cn-product/README.md) |
| frontend | `cn-frontend-design` | 同上 · [pack README](./packs/cn-frontend/README.md) |
| mobile | `cn-mobile-design` | [pack README](./packs/cn-mobile/README.md) |
| agent | `cn-agent-design` | [pack README](./packs/cn-agent/README.md) |
| backend | `cn-backend-design` | [pack README](./packs/cn-backend/README.md) |
| delivery | `cn-delivery-design` | [pack README](./packs/cn-delivery/README.md) |
| ai-dev | `cn-ai-dev-design` | [pack README](./packs/cn-ai-dev/README.md) |
| skillware | `cn-skillware-design` | [pack README](./packs/cn-skillware/README.md) |

概念（推理环 / Settled 守恒）→ [docs/zh/concepts.md](./docs/zh/concepts.md)

---

## 仓库结构

```text
meta/           家族契约（中文权威）：推理环、产出合同、distill、审阅
docs/zh|en/     用户文档（双语成对）
packs/cn-*      可独立安装的域技能包
hosts/          Cursor 等宿主薄入口
```

---

## GitHub Topics / About

仓库 About 已配置（维护对照）：

`agent-skills` · `cursor` · `claude-code` · `system-design` · `software-architecture` · `frontend` · `backend` · `devops` · `ai-agents` · `react` · `nextjs`

Description:  
`Composable system design skills for AI coding agents (Cursor / Claude) — frontend, backend, agent, delivery, product framing, AI-dev workflow`

---

## License

[MIT](./LICENSE) · 成熟度见 [docs/zh/packs.md](./docs/zh/packs.md)
