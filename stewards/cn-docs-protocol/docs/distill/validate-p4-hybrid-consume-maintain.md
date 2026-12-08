# Validate P4 · hybrid stack + consume/maintain

目标：`stewards/cn-docs-protocol`  
原料：`sources-p4.md` · `claims-p4.jsonl`  
约束：不新建平行 surface；不蒸进 `cn-ai-dev` / `cn-sw-*`；P0–P3 已锁不重写。

## Validate 表

| id | claim（缩） | 判定 | 强度 | Landing | 备注 |
|----|-------------|------|------|---------|------|
| C1 | 五层交付模型 | ACCEPT | 默认 | `progressive-disclosure` | 补「仅两层」缺口 |
| C2 | Standing 准入=做错∧机检不能单独拦 | ACCEPT | 默认 | `progressive-disclosure`（链 `tiers` 1–2） | 防 standing 再胖 |
| C3 | consume / maintain docs / edit skill 分表 | ACCEPT | 默认 | `changing-read` | 永久消「用 pack 乱读」 |
| C4 | beachhead **read when** | ACCEPT | 默认 | `changing-read` | 路由合同 |
| C5 | pack 自定义 protocol ≠ protocol_roots | ACCEPT | 默认 | `changing-read` + anti D/F | 加固已有句 |
| C6 | 硬规则靠机检/人闸兜底 | ACCEPT | 默认 | `anti-patterns` + progressive | Agerix 同构 |
| C7 | compaction / AST map | REJECT | — | — | 链出即可 |
| C8 | read/ vs write/ 双树 | REJECT | — | — | |
| C9 | 新 eval 陷阱 | EVAL-ONLY | — | `evals/` | |

## Fork / Default 绑架

去 Cursor/Claude 专名后 C1–C6 仍成立 → generic。未改默认「promote_requires_human」「目录≠升格」。

## 负空间闸

未删 Stress 类：tiers 四条件、lifecycle scaffold、budgets 涨顶序、diagram-policy、ai-dev 分工链仍在。

## 落地清单

1. `references/progressive-disclosure.md` — 五层 + standing 准入 + 硬闸说明  
2. `references/changing-read.md` — consume/maintain/edit 行 + read-when + 补丁字段  
3. `references/anti-patterns.md` — 新 EVAL 行（G 组或并入 D/F）  
4. `SKILL.md` — 短环步 5/6 点名 hybrid / consume·maintain（薄）  
5. `OWNERSHIP.surface.md` — progressive/changing 职责一行  
6. `docs/distill/README.md` — P4 done  
7. `evals/evals.json` + `trigger-evals.json` — 新 case / trigger  
8. `docs/scenarios.md` — 可选轻开口 H  

下一跳：`cn-skill-evals`（目标 `stewards/cn-docs-protocol`）。
