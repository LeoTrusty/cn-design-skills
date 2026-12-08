# Distill rounds（cn-docs-protocol）

过程稿只放本目录。ACCEPT 正文进 `../../references/`。

| 轮次 | 加强 | 状态 |
|------|------|------|
| **P0** | tiers + 升格/删除纪律 + ingest | **done** → `validate-p0-tiers-ingest.md` |
| **P1** | config-min + budgets + progressive-disclosure | **done** → `validate-p1-config-budgets.md` |
| **P2** | lifecycle + diagram-policy | **done** → `validate-p2-lifecycle-diagram.md` |
| **P3** | changing-read + anti-patterns 加固 | **done** → `validate-p3-changing-read-anti.md` |
| **P4** | hybrid 五层 + consume/maintain/edit + read when | **done** → `validate-p4-hybrid-consume-maintain.md` |
| **evals** | 陷阱套件 + iteration-1 冒烟 | **done** → `../../evals/`（`cn-skill-evals`） |
| **P5** | Determinism + Tier1 scripts（scaffold gap / budgets） | **landed** → `../../scripts/` · `../../references/checkers.md` · SKILL 短环 |
| **evals P5** | scaffold gap + budget-red 案例 + trigger | **done** → `../../evals/` iteration-2 |
| 之后 | 可选 n≥3 全套 LLM 打分；hooks（宿主能挂再加） | 待做 |

机器：`cn-skill-distill` → `cn-skill-evals`（产物 `stewards/cn-docs-protocol/evals/`）。
