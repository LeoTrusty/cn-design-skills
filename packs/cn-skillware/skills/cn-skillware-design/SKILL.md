---
name: cn-skillware-design
description: >
  This skill should be used when the user asks to design a production skillware /
  agent-harness product: installable skills with scripts, hooks, commands, config
  overlay, artifact DAG, evals, multi-host packaging — like ECC, boss-skill, or
  BMAD scale. Drive by composing cn-sw-* blocks. Not toy SKILL.md scaffolding
  (skill-creator), not agent-app tool/memory design (cn-agent), not business-code
  change workflows (cn-ai-dev). Use whenever this concern is active, even if they
  do not name `cn-skillware-design`.
---

# Skillware product design (orchestrator)

Drive **production skill/agent product architecture** by composing `cn-sw-*` blocks.
Output is a **Skillware 系统设计定稿** (surface, determinism, config layers,
artifact truth, verification, host matrix) — not a demo SKILL.md and not a
coding-change plan.

**定位：** 与 `cn-frontend-design` 同级的域编排器。既不替代 `skill-creator`，也不是它的 spec 前置；主路径不经过 skill-creator。

## First action

Load this skill fully, then drive `../../../../meta/REASONING-LOOP.md` and
`../../../../meta/DESIGN-CONTRACT.md`. Invoke building blocks by name; do not
paraphrase from memory. Prefer **两遍 Compose**; never silently flip settled
decisions. **残壳 settled** → A restore / B greenfield.

**输入约定（本 pack 自定义）：** 用户开口可以很轻——需求 / 怕什么假完成 / 宿主即可。
可粘贴样例见 `docs/scenarios.md`；用法架构见 `docs/architecture.md`。
**MVP / 具名 OOS / 六块合同写在定稿里**，不要要求用户开口前先交设计级 PRD。
意图为空时先指向 `docs/scenarios.md` 再追问。

## Routing

Typical early sequence:

1. `cn-sw-requirements-scoping` — 单 skill / pipeline / 平台 + 失败代价
2. `cn-sw-runtime-surface` — 默认 skills + commands + hooks + scripts（agents 非默认）
3. `cn-sw-determinism-boundary` — 假完成必须脚本/hooks 否决
4. `cn-sw-orchestration` — 阶段机 / DAG / continuation（若多阶段）
5. `cn-sw-routing-catalog` — 触发与 catalog / 安装组
6. `cn-sw-config-overlay` + `cn-sw-artifact-truth` — **配置三分** vs 产物真相源（勿混）
7. `cn-sw-progressive-load` — 入口短、按需 references
8. `cn-sw-authority-review` — 是否需要独立 verifier（可选 subagent）
9. `cn-sw-verification-stack` — Tier1–3 与 CI 门禁
10. `cn-sw-packaging-release` + `cn-sw-host-adapter` — 分发与宿主投影
11. `cn-sw-scaling-evolution` — 10× 模块/平台演进
12. `cn-sw-architecture-diagram` — 定稿图

## Guardrails

- **Scripts-first for gates; LLM for judgment.** 能被存在性/schema/路径判定的，脚本或 hooks 必须能否决。
- **配置 ≠ 产物。** `_bmad/` 类安装态/custom 归 config；`_bmad-output/` / `.boss/<feature>/` 归 artifact。
- **Host agents 默认不要。** 人格/subagent 仅在 authority/orchestration 有理由时引入；投影细节归 host-adapter。
- **不输出 skill-creator brief**；单文件冷启动旁路不进 Answer contract。
- **Agent 应用内工具/记忆** → 链 `cn-agent-*`；**改业务代码工作流** → 链 `cn-ai-dev-*`；**CI/发布拓扑** → 链 `cn-delivery-*`。
- Prefer cheapest surface that meets failure cost — except Settled 守恒.
- Score weakest dimension before wrap-up（假完成、路由碰撞、上下文膨胀、自审、宿主漂移）。

## Answer contract

Family Required chapters apply. Skillware-specific minimum:

1. Clarify — 产品主类 + 具名 OOS + MVP 能力 2–4 + 用户旅程（install→run→upgrade）含 empty/error/deny。
2. Quantify — 表面数、脚本门禁覆盖（关键完成条件 %）、产物 schema 规模、配置层数、Tier 进 CI 数、宿主数（初值待测 OK）。
3. Compose — skill-tagged：**Surface map**、**Determinism table**、**Artifact DAG/schema**、**Config overlay 合同（三分）**、**Verification tiers**、**Host matrix**。
4. Decision table · Stress · Pivot · Weakest · Skills composed · Heading provenance.
5. Settled patch → Decision delta.

### Heading provenance

| Heading | Tag |
|---------|-----|
| Clarify — 产品形状与失败代价 | `cn-sw-requirements-scoping` |
| Quantify — 表面/门禁/配置预算 | `cn-skillware-design` (+ owning blocks) |
| Runtime surface | `cn-sw-runtime-surface` |
| Determinism / 完成条件否决 | `cn-sw-determinism-boundary` |
| Orchestration / 阶段 | `cn-sw-orchestration` |
| Routing / catalog | `cn-sw-routing-catalog` |
| Artifact truth | `cn-sw-artifact-truth` |
| Config overlay / 三分 | `cn-sw-config-overlay` |
| Progressive load | `cn-sw-progressive-load` |
| Authority / review | `cn-sw-authority-review` |
| Verification tiers | `cn-sw-verification-stack` |
| Packaging / release | `cn-sw-packaging-release` |
| Host adapter | `cn-sw-host-adapter` |
| Scaling | `cn-sw-scaling-evolution` |
| Diagram | `cn-sw-architecture-diagram` |
| Stress / Pivot / Trade-offs / Weakest / delta | `cn-skillware-design` |

## Building-blocks index

| When… | Use |
|-------|-----|
| 单 skill vs pipeline vs 平台 | `cn-sw-requirements-scoping` |
| 暴露哪些运行时把手 | `cn-sw-runtime-surface` |
| 谁否决「完成」 | `cn-sw-determinism-boundary` |
| 多阶段怎么接 | `cn-sw-orchestration` |
| 怎么被发现/安装分组 | `cn-sw-routing-catalog` |
| 产物落哪、schema | `cn-sw-artifact-truth` |
| 项目配置/custom | `cn-sw-config-overlay` |
| 上下文膨胀 | `cn-sw-progressive-load` |
| 谁审、能否自批 | `cn-sw-authority-review` |
| eval/CI 分层 | `cn-sw-verification-stack` |
| 怎么发版分发 | `cn-sw-packaging-release` |
| 多宿主路径 | `cn-sw-host-adapter` |
| 何时升级到平台 | `cn-sw-scaling-evolution` |
| 画图 | `cn-sw-architecture-diagram` |
