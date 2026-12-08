---
name: cn-skill-distill
description: >
  Maintainer-only: distill external knowledge into cn-design-skills packs
  (frontend / mobile / agent / backend / delivery / product / ai-dev / skillware)
  or stewards (e.g. tool-framing, docs-protocol). Triage, validate, route by
  ownership, apply contract-shaped edits. Do NOT use for product/architecture
  design sessions — those use cn-*-design or steward framing skills. Explicit
  invocation only.
---

# Skill distill（家族维护）

把外部知识变成 **改变决策** 的 pack / steward 更新，或明确拒绝。先读：

1. `meta/DESIGN-CONTRACT.md`（域定稿合同；steward 正文不套全量合同，仍可作「别写成定稿章节」参照）
2. `meta/OWNERSHIP.md` + 目标 `packs/<pack>/meta/OWNERSHIP.pack.md` **或** `stewards/cn-<purpose>/OWNERSHIP.surface.md`
3. 目标 skill 现有 `SKILL.md` / `references/`（禁止盲追加）

## 输入

**必填：** 外部材料（粘贴、笔记、摘要、postmortem、文档摘录）。

**可选默认：**

| 旋钮 | 默认 |
|------|------|
| 目标 pack / steward | 从材料推断；不清则问（须唯一） |
| 平台范围 | 先 vendor-neutral / generic |
| 允许新建积木 | **no**（steward 默认加深 `references/` 扁册，不新建平行 surface） |
| 自动落地 | 先出 Validate 表；用户说「直接落地」可跳过确认但仍须 Validate |
| Git commit | 除非用户明确要求，否则不做 |

## Triage

拆成原子 claim。**临时 ACCEPT** 需同时：

1. Decision-changing（改选项、权衡触发、压力缓解、clarify 问题、或 provider 限额）
2. 非冗余
3. 落在目标 pack **或** steward 设计/工程推理范围内（非营销、非整页成品模板；ai-dev=工程工作流原则；steward=治理/工具 framing）

**REJECT：** 背诵整站架构、百科填充、纯模型已知理论、重复已有归属、不稳定 trivia。

**EVAL-ONLY：** 适合进 evals，不进正文。

**硬闸（工具 vs 业务 vs docs）：** CLI / MCP / companion skill / DevTool 切刀类 claim → `stewards/cn-tool-framing`；**禁止**蒸进 `cn-product-*`。业务 JTBD / 付费证据 → `cn-product`。Skill **壳**细部 → `cn-skillware` / `cn-sw-*`。受管 md 分层/升格/预算/路径配置 → `stewards/cn-docs-protocol`；**禁止**蒸进 `cn-ai-dev` 正文当文档百科。

## Landing + Fork test（多栈必做）

| Landing | 条件 |
|---------|------|
| `packs/.../SKILL.md` / 正文 generic 层 | 去掉栈名词后仍改变决策 |
| `packs/.../references/providers/<platform>.md` | 仅该平台映射/限额/API |
| **`stewards/cn-<purpose>/references/<file>.md`** | steward 决策知识（扁一层；过程稿不放这） |
| **`stewards/cn-<purpose>/SKILL.md`** | 仅改编排闸 / When NOT；不堆百科 |
| `new-block-proposal` | options 集合都变；或 allow-new-block |

过程文件（`claims-*.jsonl`、`validate-*.md`、`_*`）只进目标面的 `docs/distill/`，**不得**升格为 standing references。

**Fork test：** 删掉 React/RN/Flutter/… 专有名词后 claim 是否仍成立？  
- 是 → generic  
- 否 → 对应 provider  
- options/trade-off 表无法共用 → **禁止**塞 provider，提案新块或拆 pack

**Default 绑架检查：** 单一栈习惯不得改写 generic 的默认配方。Steward **不要**为 Cursor/Claude 建 `providers/` 深树（宿主投影归 `cn-sw-host-adapter`）。

## Validate

对临时 ACCEPT：权威来源正确性、default vs heuristic、更弱→更强缓解阶梯、强度标签（默认 / 可选 / 仅 deep-dive）。博客/面试文是原料不是权威。

## 落地

合同形编辑 → 更新 ownership / trigger evals（若路由变）→ 向用户展示变更摘要。不提交 git，除非用户要求。

## 落地后交接（强制提醒）

正文 / provider / ownership 落盘后，**下一跳**是家族协议
[`meta/skill-evals/SKILL.md`](../skill-evals/SKILL.md)（`cn-skill-evals`）：

1. **更新或新增** evals：pack → `packs/<pack>/meta/evals/`；steward → `stewards/cn-<purpose>/evals/`。
2. 执行 **with-skill vs baseline** 打分，写入 `iteration-N/`（若该面已启用）。

在 distill 结束汇报里写明目标 pack **或** steward，并提示用户调用 `cn-skill-evals`（或授权本会话继续跑）。  
**目标必须明确**；未指定且上下文不能唯一推断时，硬闸让用户选择——不要默默猜目标开打分。

## 负空间 / 邻域不回归（防显著性偏置）

蒸馏正确落地某一 claim 后，编排注意力会偏向新段落，**静默削弱**未改动的合同块（Stress、Pivot、Catalog、out-of-scope、settled 决策）。落地后做一次轻量闸：

1. 若 pack 有 **设计 fixture** / 上一版 `docs/design` settled 样例：对同一提示再跑（或人工 diff 决策表），**只允许**与本轮 ACCEPT 相关的增强。
2. **无关 Decision 翻转**、或 Required 章节（见 `meta/REASONING-LOOP.md`）被删/被 Weakest 顶替 = **蒸馏或编排回归失败**，即使新 claim 本身正确。
3. 禁止用「正文更短更干净」当理由删除 Stress/Pivot/Catalog 合同块。

完整可测回归（断言 + with/base 分数）走 `cn-skill-evals`，不要用本轻量闸代替。
