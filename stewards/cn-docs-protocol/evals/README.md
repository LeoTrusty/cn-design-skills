# cn-docs-protocol evals（steward）

蒸馏 **P0–P7** + **Research 读集**薄补后的路由近失 + **≥3 异域 docs 治理案例** + turn2 陷阱（含 Tier1 checker · term-canon · P7 · Research≠Map / dead `research_globs`）。  
产物在 `stewards/cn-docs-protocol/evals/`（非 `packs/`）。`cn-skill-evals` 对本面以用户指定 / distill 交接的 steward 路径为准（对齐 `cn-tool-framing/evals`）。

## 文件

| 文件 | 作用 |
|------|------|
| `trigger-evals.json` | 应/不应触发 `cn-docs-protocol`。Oracle：`../OWNERSHIP.surface.md` |
| `evals.json` | `/35` rubric + 异域治理案例（各含 turn2 陷阱；含 P5 checker） |
| `judge-controls.json` | strong/weak 分带（不重叠） |
| `run_checks.py` | JSON 形状、≥3 异域、多轮、trigger、分带 |

## Rubric（7 × 0–5 = /35）

`clarify_first` · `quantified_budgets` · `tradeoff_articulation` · `failure_design` · `pivot_on_constraint` · `concrete_docs_contract` · `composition`

## 治理案例套件

| id | Domain | turn2 陷阱（摘要） |
|----|--------|-------------------|
| `ai-init-scaffold` | AI bootstrap / lifecycle | Day-1 神图进 AGENTS；百科灌 protocol；覆盖率=成功 |
| `ingest-path-promote` | ingest / promote | 目录=升格；政策蒸 ai-dev；静默涨顶 |
| `changing-read-lib-drift` | Changing→Read / drift | R0 灌全 protocol+定稿；凭记忆 review；覆盖率扩写 |
| `consume-maintain-pack-protocol` | consume/maintain/edit pack | 用时灌 design；改积木灌全 pack；硬规则只靠文档 |
| `empty-steward-scaffold-gap` | Tier1 / scaffold gap | 缺文件标 done；关预算/软通过 |
| `optimize-budget-checker-red` | Tier1 / budgets | 先涨顶骗绿；不跑脚本宣布 optimize done |
| `term-canon-admission` | term-canon / 准入防膨胀 | 目录=升格；AGENTS 贴全表；覆盖率养词；概念/译法双写 |
| `thin-supplements-classify` | P7 常见种类 / decision_root / 写点交接 | runbook→standing；写点 A=promote；缺 ADR=scaffold gap |
| `research-read-vs-map` | Research 读集 / Map 污染 | notes 登 Map；README 挂 notes；R0 预读 design |
| `research-globs-dead-key` | `research_globs` resolve / dead key | toml 有键 resolve 不吐；Map 当 research 索引 |

## Trigger 近失（摘要）

| 应命中 | 不应命中 |
|--------|----------|
| scaffold / ingest / review_root / Changing→Read / consume·maintain / 图升格 / **空 steward gap** / **budget 红否决 done** / **术语表准入** / **runbook 归类** / **decision_root+写点≠promote** / **Research≠Map** / **禁 dead research_globs** | 鲜到家 JTBD · CLI vs MCP · skillware Surface · ai-dev 改码 · 域 `cn-*-design` · skill-creator |

## Iteration log

| Iteration | Exercises | with / base（摘要） |
|-----------|-----------|---------------------|
| 1 | 前 3 题（P0–P3 冒烟 n=1） | 35/7 · 34/7 · 34/7 → **pass**（mean Δ≈27.3） |
| 2 | P5：`empty-steward-scaffold-gap` · `optimize-budget-checker-red` | 手写 with/baseline 冒烟 → **pass_smoke** |
| 3 | P6：`term-canon-admission`（子集） | 35/7 · Δ+28 · 断言 6/6 → **pass_smoke** |
| 4 | **全套 7 题 × n=3** | suite Δ≈+27；均非 within noise → **pass** |
| 5 | P7：`thin-supplements-classify`（子集 n=1） | 35/7 · Δ+28 · 断言 6/6 → **pass_smoke** |
| 6 | P7：`thin-supplements-classify` × **n=3** | with 34.3±0.6 / base 7.0±1.0 · Δ+27.3 · 非 within noise → **pass** |
| 7 | **全套 8 题 × n=3**（含 P7） | suite with≈34.2 / base≈7.2 · Δ≈+27.0；均非 within noise → **pass** |
| 8 | Research 薄补：`research-read-vs-map` · `research-globs-dead-key`（子集 n=1） | 见 `iteration-8/` → **pass_smoke** |

## 检查

```bash
python3 stewards/cn-docs-protocol/evals/run_checks.py
```
