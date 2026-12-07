# cn-ai-dev-skills

**AI 驱动工程工作流** pack。把「人少介入」的变更跑成可审产物：变更类型路由 → 瘦上下文 → 决策/规格 → 实现环 → 证据 → 审阅 → 回写；**不**写产品 JTBD、系统架构百科、或 CI 平台拓扑。

**状态：** `0.1.0` + **R1** + **R2-FE** + **R3-BE/Mobile**（契约真源、job/webhook 第二路径、migration 登记、Mobile deep-link/permission/sheet/offline 表面与证据菜单）。impl-loop 等仍可继续加深。

## Install

```bash
npx skills add ./packs/cn-ai-dev
claude --plugin-dir ./packs/cn-ai-dev
```

## Entry

- Skill: `cn-ai-dev-design`
- Command: `/design-ai-dev`
- Agent: `cn-ai-dev-orchestrator`

## Building blocks

| Skill | Role | Distill |
|-------|------|---------|
| `cn-ai-dev-design` | Orchestrator | R1 |
| `cn-ai-dev-change-router` | Method — 变更类型与配方 | R1 |
| `cn-ai-dev-project-context` | Method — 瘦 AGENTS/CONSTRAINTS/Map + Surface | R1+R2-FE |
| `cn-ai-dev-decision-docs` | Method — ADR / 决策阶梯 / 回写 | R1 |
| `cn-ai-dev-autonomy-contract` | Method — 续跑、人闸、写点 A/B/C | R1+R2-FE |
| `cn-ai-dev-impl-spec` | Method — 实现规格 | R2 stub |
| `cn-ai-dev-research` | Method — 调研轨 | R2 stub |
| `cn-ai-dev-brownfield-align` | Method — 对齐已有实现 / 挖 surface | R2-FE |
| `cn-ai-dev-task-slice` | Method — 原子切片 | R2 stub |
| `cn-ai-dev-impl-loop` | Method — Isolate→实现→提交 | R2 stub |
| `cn-ai-dev-verification` | Method — DoD / 证据菜单 | R2-FE |
| `cn-ai-dev-code-review` | Method — L0–Ln + 审阅 | R2-FE |
| `cn-ai-dev-refactor-wave` | Method — 重构波次 | R2 stub |
| `cn-ai-dev-bootstrap` | Method — 新仓骨架 | R2 stub |
| `cn-ai-dev-flow-diagram` | Render | R2 stub |

## Ownership 边界

- 产出是 **工程变更计划与执行合同**，不是产品 framing、不是分布式/前端架构定稿。
- 产品范围 → `cn-product-*`；架构热点 → 对应 `cn-*-design`；发布/CI 深写 → `cn-delivery-*`。
- 设计定稿合同审阅仍走 `cn-design-doc-review` + 本 pack overlay。
