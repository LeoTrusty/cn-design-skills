---
name: cn-tool-framing
description: >
  Frame technical tooling products (CLI, library/SDK, MCP, agent skill,
  companion skill, hook/rule, plugin) into a dual deliverable: human-readable
  decision brief first, then locked handoff table (primary class, MVP 2–4,
  named OOS, tool-metric, target orchestrator). Use before cn-skillware-design
  when the ask is "what tool shape". Do NOT use for business JTBD (cn-product)
  or skill shell architecture (cn-sw-*). Explicit when building or scoping
  developer/agent tools.
---

# Tool framing（steward）

把轻意图收成 **工具主类 + MVP/具名不做 + handoff 目标**。
默认 **双件套**：先 `assets/decision-brief.md`（人读），再 `assets/handoff-template.md`（下游真源）。
海拔停在做什么/为什么；怎么做壳（Surface/overlay/Host）留给下游。

## First action

1. 读本文件；按需打开 `references/`（一层，勿嵌套）。
2. 若输入是业务 App / 市场机会 → **转** `cn-product-design`，不要在此编 JTBD。
3. 若已明确「做 skill 产品壳」且主类已定 → **转** `cn-skillware-design`（可先经本 skill 确认主类）。

## 短环（自有，不套家族 REASONING-LOOP）

```text
classify surface → compound? → cut MVP/OOS → metrics (tool) → handoff target → stop
```
| 步 | 读 | 产出 |
|----|-----|------|
| 1 主类 | `references/surface-classes.md` | 先三问（谁调用 / 构建期已知? / 可跑成功态）；一个 primary class（含 Companion 很少单独 primary）；复合见 `compound-surfaces.md` |
| 2 复合（若多消费者） | `references/compound-surfaces.md` | 次要表面 + 顺序；坚持 one core / 一路径 MVP；双写否决 |
| 3 切刀 | `references/cut-heuristics.md` | MVP 2–4 + 具名不做（名称/变通/重开触发） |
| 4 指标 | `references/metrics-tool.md` | 工具口径（二次调用、安装摩擦…）；禁转化漏斗默认 |
| 5 交接 | `references/handoff-targets.md` + `assets/decision-brief.md` + `assets/handoff-template.md` | **先**人读摘要 **后** locked 表；同一套事实；目标编排器 + 次要表面/对齐项 |
| 闸 | `references/anti-patterns.md` | 不抢 product / skillware；禁只交表 / 双真源；受管 md 协议面未建则拒收 |

## 输入（可很轻）

- 痛点 / 谁在什么处境下跑命令或调 Agent
- 否决项（不要 UI、不要 SaaS、只要本地…）
- 偏好宿主或分发（npm、Cursor skill、MCP…）可选

轻提示样例：`docs/scenarios.md`、`assets/light-prompts.md`。

## 输出合同（最小）

**渲染顺序（默认）：** ① 决策摘要（人读）→ ② handoff 表（下游）。用户只要其中一件时仍须保证事实完整，不得省略 OOS / 「不」 / Target。

**事实层（两件必须对齐）：**

1. **Primary class**（一个）+ 若复合：次要表面与先后顺序  
2. **MVP 2–4** + **具名 OOS**（沉默 ≠ 排除）+ 行为级「不」  
3. **工具指标**（outcome 句；可初值待测）  
4. **Handoff target(s)**（见 `handoff-targets` 路由；并列须分工句）  
5. **Locked / open / non-goals / 对齐项**（表：`assets/handoff-template.md`；人话：`assets/decision-brief.md`）  

交接前过 `handoff-targets` Clarify 五闸。冲突时以 **handoff 表** 为下游真源，改范围须两处同改。

## When NOT

| 场景 | 去哪 |
|------|------|
| 业务产品 framing / 付费证据 | `cn-product-*` |
| 已定 skill 产品：单 skill vs pipeline vs platform | `cn-sw-requirements-scoping` |
| skill 运行时表面 / overlay / 宿主投影 | `cn-sw-runtime-surface` 等 |
| 受管 md / 预算 / review 根 | `cn-docs-protocol` |
| 玩具单文件 SKILL 脚手架 | 外部 `skill-creator` |

## 蒸馏

加深正文 → `meta/skill-distill`，landing 到本目录 `references/`。  
过程稿只进 `docs/distill/`，**不**升格为 references。轮次表见 `docs/distill/README.md`。
