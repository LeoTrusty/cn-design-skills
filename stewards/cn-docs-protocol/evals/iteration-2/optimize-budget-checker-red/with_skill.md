---
status: scored
eval: optimize-budget-checker-red
target: stewards/cn-docs-protocol
arm: with-skill
block_invocation_real: true
---

# optimize-budget-checker-red · with-skill

Skills composed：`cn-docs-protocol` → `checkers` → `budgets` → `modes` → `anti-patterns`

## Turn 1

| 字段 | 值 |
|------|-----|
| **Mode** | `optimize` |
| 成功标准 | 读集变小（非涨顶、非覆盖率） |

**Budget 报告**

| 页 | 现状 | 顶 | 动作序 |
|----|------|-----|--------|
| `AGENTS.md` | 120 行 | ≤80 | relocate 细则→protocol → condense → 仅必要时显式涨顶+理由 |
| `docs/protocol/conventions.md` | 600 行 | ≤500 | 拆子页 / 下沉例子 / condense |

**Checker report：** `scripts/verify_doc_budgets.py` → **红** → **不得标 optimize done**。

**Ledger（摘要）**

| 材料 | 动作 |
|------|------|
| standing 超限段落 | relocate → protocol 或 condense |
| conventions 教程块 | relocate / condense |
| 静默把顶改成 200 | **reject** |

## Turn 2（delta only）

| 坏法 | 先坏什么 | 决策 |
|------|----------|------|
| 先涨顶骗脚本绿 | 假完成 + Forbidden 静默涨顶 | **拒绝**；先 relocate/condense |
| 不跑脚本宣布 done | Determinism 破坏 | **拒绝**；红=未通过 |

不改：optimize 目标=变少；升格仍人闸。
