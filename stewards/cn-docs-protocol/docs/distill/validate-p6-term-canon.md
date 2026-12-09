# Validate P6 · term canon + surface terms

目标：`stewards/cn-docs-protocol`  
原料：`sources-p6.md` · `claims-p6.jsonl`  
约束：不蒸 DSH 领域词；不蒸进 `cn-ai-dev`；P0–P5 已锁不重写；新建扁册经用户「落地 P6」授权。

## Validate 表

| id | claim（缩） | 判定 | 强度 | Landing | 备注 |
|----|-------------|------|------|---------|------|
| C1 | 仓级概念术语表：一词一义 | ACCEPT | 默认 | `term-canon.md` | 形状借鉴 glossary，非词条搬家 |
| C2 | 概念表 ≠ 译法表 | ACCEPT | 默认 | `term-canon.md` | 防双 home |
| C3 | 准入四条件（行为/跨会话/排他/单 home） | ACCEPT | 默认 | `term-canon.md` | 对齐升格精神 |
| C4 | 拒收：营销/WIP/机检可替/私有绰号/栈 trivia | ACCEPT | 默认 | `term-canon.md` | 防膨胀核心 |
| C5 | 默认 protocol；standing 仅一行指针 | ACCEPT | 默认 | `term-canon` + progressive | |
| C6 | 薄条目 + 预算 + optimize=变少 | ACCEPT | 默认 | `term-canon` + budgets | |
| C7 | 可选 `term_canon_path` / `terminology_path` | ACCEPT | 默认 | `config-min` + `_lib` | 非 scaffold P0 |
| C8 | Changing→Read 命名冲突才开 | ACCEPT | 默认 | `changing-read` | |
| C9 | 本面词表 = `surface-terms.md` | ACCEPT | 默认 | `surface-terms.md` | 禁裸 glossary.md |
| C10 | 蒸 seam/Ralph 等 | REJECT | — | — | |
| C11 | 陷阱题 | EVAL-ONLY | — | `evals/` | |

## Fork / Default 绑架

去 DeepSeek/Cordis/Ralph 专名后 C1–C9 仍成立 → generic。  
未改：`promote_requires_human`、目录≠升格、scaffold 仍只 P0（不强制建术语表）。

## 负空间闸

未删/未弱化：tiers 四条件、lifecycle scaffold、budgets 涨顶序、diagram-policy、consume/maintain 分表、checkers Determinism、ai-dev 分工链。

## 落地清单

1. `references/term-canon.md`（新）  
2. `references/surface-terms.md`（新）  
3. `references/config-min.md` · `scripts/_lib.py` · `resolve_docs_config.py` · `assets/docs.toml.example`  
4. `references/changing-read.md` · `anti-patterns.md` · `budgets.md` · `tiers.md`（薄链）  
5. `SKILL.md` · `OWNERSHIP.surface.md` · `docs/scenarios.md` · `docs/distill/README.md`  
6. `evals/evals.json` · `trigger-evals.json`（新 case / trigger；打分交 evals）

下一跳：`cn-skill-evals`（目标 `stewards/cn-docs-protocol`）。
