# Note — 双件套输出（人读摘要 + handoff）

**状态：** 用户反馈「非 PRD 合同表看不懂」→ 选定方案 A → **直接落地**（非完整 R 轮蒸馏）。  
**过程稿：** 本文件；**不**升格为 references。

## Claim（ACCEPT）

| ID | Claim | Landing |
|----|-------|---------|
| H1 | 默认输出双件套：先 `decision-brief`（人读），后 `handoff-template`（下游真源） | `SKILL.md` 输出合同；`handoff-targets` |
| H2 | 两件同一套 Locked；冲突以 handoff 表为准；改范围须同改 | `decision-brief.md` 映射表；anti-patterns |
| H3 | 摘要 ≠ cn-product 业务 PRD 百科（延续 R5 REJECT「通用 PRD handoff」） | anti-patterns；brief 抬头 |
| H4 | evals 断言检查双件套与对齐 | `evals/evals.json` |

## REJECT（保持）

- 用外部「通用 PRD handoff」模板替换本 steward 合同形（R5 G12）。

## 变更文件

- `assets/decision-brief.md`（新）
- `assets/handoff-template.md`、`SKILL.md`、`references/handoff-targets.md`、`references/anti-patterns.md`
- `OWNERSHIP.surface.md`、`evals/evals.json`

## 下一跳

- `cn-skill-evals` iteration-3：全套件双件套断言 + **n=3** 方差 → **pass**（见 `evals/iteration-3/`）。
- commit 仅当用户授权。
