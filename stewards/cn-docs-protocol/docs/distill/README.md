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
| **P6** | term-canon（仓级养词协议）+ surface-terms（本面规范词）+ 准入防膨胀 | **done** → `validate-p6-term-canon.md` |
| **evals P6** | 术语全表进 standing / 覆盖率加词等陷阱 | **done** → `../../evals/iteration-3/`（`term-canon-admission` 冒烟） |
| **evals 全套 n≥3** | 7 题 × 3 跑 | **done** → `../../evals/iteration-4/` |
| **P7** | 薄补：decision_root · 常见种类归类 · 多文件 standing · ai-dev 写点≠promote | **done** → `validate-p7-thin-supplements.md` |
| **evals P7** | runbook→standing / 写点A当promote / 缺ADR报gap | **done** → iter-5 冒烟；iter-6 n=3；**iter-7 全套 8×n=3 pass** |
| 之后 | 可选真实 Agent 农场复核；hooks（宿主能挂再加） | 待做 |

机器：`cn-skill-distill` → `cn-skill-evals`（产物 `stewards/cn-docs-protocol/evals/`）。
