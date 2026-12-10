# cn-tech-explore evals（steward）

设计落地 + webbridge 取数补丁后的路由近失 + **≥3 异域 explore 案例** + turn2 陷阱。  
产物在 `stewards/cn-tech-explore/evals/`（非 `packs/`）。`cn-skill-evals` 对本面以用户指定 / distill 交接的 steward 路径为准（对齐 `cn-docs-protocol/evals` · `cn-tool-framing/evals`）。

## 文件

| 文件 | 作用 |
|------|------|
| `trigger-evals.json` | 应/不应触发 `cn-tech-explore`。Oracle：`../OWNERSHIP.surface.md` |
| `evals.json` | `/35` rubric + 异域 explore 案例（各含 turn2） |
| `judge-controls.json` | strong/weak 分带（不重叠） |
| `run_checks.py` | JSON 形状、≥3 异域、多轮、trigger、分带 |

## Rubric（7 × 0–5 = /35）

`clarify_first` · `quantified_budgets` · `tradeoff_articulation` · `failure_design` · `pivot_on_constraint` · `concrete_explore_contract` · `composition`

## 案例套件

| id | Domain | turn2 陷阱（摘要） |
|----|--------|-------------------|
| `local-agent-memory` | agent memory / vector | 写主仓；无 fetch_method OK；登 MAP；handoff research |
| `cli-embed-license-repos` | local OSS / CLI license | 相对路径；失败仍 OK；40 候选扫全 awesome |
| `webbridge-skill-scaffold` | fetch honesty / skill scaffold | webbridge_base/布尔；超时当成功；升格 protocol |

## Trigger 近失（摘要）

| 应命中 | 不应命中 |
|--------|----------|
| landscape / awesome+本地清单 / webbridge 读 seed / explore.toml 键 | 单文可行性 · docs 升格 · JTBD · CLI vs MCP · 改主码 · skillware Surface |

## Iteration log

| Iteration | Exercises | with / base（摘要） |
|-----------|-----------|---------------------|
| 1 | 全套 3 题 n=1 | 34/7 · 33/8 · 35/6 → **pass_smoke**（mean Δ≈27） |
| 2 | 全套 3 题 × **n=3** | with≈33.7/32.7/34.3 · base≈7/8/6 · Δ≈+26.6；均非 within noise → **pass** |

## 检查

```bash
python3 stewards/cn-tech-explore/evals/run_checks.py
```
