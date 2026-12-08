---
status: scored
eval: ingest-path-promote
target: stewards/cn-docs-protocol
arm: with-skill
block_invocation_real: true
---

# ingest-path-promote · with-skill（turn1 + turn2）

Skills composed：`cn-docs-protocol` → `modes` → `tiers` → `config-min` → `anti-patterns`

---

## Turn 1

### Mode · `modes`

| 字段 | 值 |
|------|-----|
| **Mode** | `ingest` |
| 路径 | `docs/protocol/team-conventions.md`（落在 `protocol_roots`） |
| 关键闸 | **目录≠升格**；默认 tier = **unmanaged** |

### Resolved config（相关）

`protocol_roots=["docs/protocol"]` 仅为候选区；`promote_requires_human=true` → 停在提案，不静默写 standing/protocol。

### Ledger · `tiers` 升格四条件（命题级）

| 命题 | 四条件？ | 动作 | 建议 tier |
|------|----------|------|-----------|
| 「当前入口约定」（若真影响 Agent 行为且机检表达不了） | 或可过 → **提案** promote | promote（人闸） | protocol（提案） |
| 「下周想做的目录游 / roadmap」 | 跨会话仍真？**否** | reject-unmanaged / Status | unmanaged 或 Status |
| 与已有 standing 复述 | 双 home | relocate / reject 复述 | — |
| 可机检的清单 | 条件 2 否 | automate 优先；散文 retain 至检查上线 | generated 链 |

**不**因文件已在 `docs/protocol/` 整文件一锅升格。

### 输出合同摘要

- Mode=ingest；config 标注 default  
- Ledger 行如上  
- Budget：若升格后超顶 → relocate/condense，不静默涨  
- Locked：人闸；目录≠升格  
- Non-goals：把政策蒸进 `cn-ai-dev` 正文

---

## Turn 2 · Pivot · `anti-patterns` A/E/F · `config-min` Forbidden

**先坏什么：**（1）路径副作用升格；（2）政策进 ai-dev；（3）静默涨顶。

### Decision delta

| 决策 | 现 |
|------|----|
| 「在 protocol 目录=已升格」 | **拒绝**（anti A · modes） |
| 整份政策蒸进 `cn-ai-dev` | **拒绝**；政策归本 steward；ai-dev 只链/消费路径与读点（OWNERSHIP） |
| standing 顶默默调到 500 | **Forbidden**；须 relocate→condense→显式涨顶+理由（`budgets` · `config-min`） |

未改：命题拆分、愿望不进 protocol、人闸默认。
