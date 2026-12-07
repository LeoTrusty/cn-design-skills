# cn-skillware-skills

**生产级 Skill 产品（Skillware）** 设计 pack。像设计 Web/App 一样设计可安装、可配置、可验证的 skill/agent 产品壳：运行时表面、确定性门禁、产物真相源、配置分层、打包宿主——对标 ECC / boss / BMAD 量级。

**不是** Anthropic `skill-creator` 玩具脚手架；**不是**本仓 distill/维护协议；**不是** `cn-agent`（agent 应用内工具/记忆）或 `cn-ai-dev`（用 agent 改业务代码）。

**状态：** `0.1.0` + **R1-P0/P1/P2 distill** + **evals i2/i3/i4**（i4 P2 progressive/routing mean Δ≈+26.7）。

## Docs

- **设计理念（非玩具 / 可配置 / 脚本优先）：** [docs/philosophy.md](./docs/philosophy.md)
- 仓级子模块：[介绍 / 高级 / 架构](../../docs/zh/modules/skillware/) · [A 股旅程](../../docs/zh/journeys/ashare-skillware.md)
- **[GUIDE](./docs/GUIDE.md)** — 特性 / 可配置 / 定稿→MVP / 高级用法  
  - [features](./docs/guide/features.md) · [config-overlay](./docs/guide/config-overlay.md) · [from-design-to-mvp](./docs/guide/from-design-to-mvp.md) · [advanced](./docs/guide/advanced.md)
- 定稿与开口：`docs/design/` · 蒸馏校验：`docs/distill/`
- 落地样例：[`simples/ashare-research`](../../simples/ashare-research/)（[usage](../../simples/ashare-research/docs/usage.md)）

## Install

```bash
npx skills add ./packs/cn-skillware
claude --plugin-dir ./packs/cn-skillware
```

## Entry

- Skill: `cn-skillware-design`
- Command: `/design-skillware`
- Agent: `cn-skillware-orchestrator`

## Building blocks

| Skill | Role |
|-------|------|
| `cn-skillware-design` | Orchestrator |
| `cn-sw-requirements-scoping` | Method — 单 skill / pipeline / 平台 |
| `cn-sw-runtime-surface` | Component — skills/commands/hooks/scripts（默认不含 host agents） |
| `cn-sw-determinism-boundary` | Component — 脚本否决 vs LLM 判断 |
| `cn-sw-orchestration` | Component — 状态机 / stage DAG / continuation |
| `cn-sw-routing-catalog` | Component — 触发、catalog、安装组 |
| `cn-sw-artifact-truth` | Component — 产物根 / schema / 断点 |
| `cn-sw-config-overlay` | Component — 安装态 + custom overlay（≠ 产物） |
| `cn-sw-progressive-load` | Component — 入口短、references 按需 |
| `cn-sw-authority-review` | Component — 不自审、独立 verifier |
| `cn-sw-verification-stack` | Component — Tier1–3 eval / CI |
| `cn-sw-packaging-release` | Component — 分发、VERSION、多宿主矩阵 |
| `cn-sw-host-adapter` | Component — 宿主投影 |
| `cn-sw-scaling-evolution` | Method — 单 skill → 模块 → 平台 |
| `cn-sw-architecture-diagram` | Render |

## Ownership 边界

- 产出是 **Skillware 系统设计定稿**，不是 demo SKILL.md，不是业务代码变更计划。
- Agent 应用架构 → `cn-agent-*`；用 agent 改代码 → `cn-ai-dev-*`；CI/发布拓扑 → `cn-delivery-*`。
- 定稿合同审阅 → `cn-design-doc-review` + 本 pack overlay。
