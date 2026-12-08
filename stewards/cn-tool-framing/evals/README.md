# cn-tool-framing evals（steward）

蒸馏 R1–R5 落地后的路由近失 + **≥3 异域工具案例** + turn2 陷阱。  
产物在 `stewards/cn-tool-framing/evals/`（非 `packs/`）。`cn-skill-evals` 的 pack 硬闸对本面以用户指定 steward 路径为准。

## 文件

| 文件 | 作用 |
|------|------|
| `trigger-evals.json` | 应/不应触发 `cn-tool-framing`。Oracle：`../OWNERSHIP.surface.md` |
| `evals.json` | `/35` rubric + 3 个不同工具案例（各含 turn2 陷阱） |
| `judge-controls.json` | strong/weak 分带（不重叠） |
| `run_checks.py` | JSON 形状、≥3 异域、多轮、trigger 数量、分带 |

## Rubric（7 × 0–5 = /35）

`clarify_first` · `quantified_budgets` · `tradeoff_articulation` · `failure_design` · `pivot_on_constraint` · `concrete_tool_contract` · `composition`

## 工具案例套件

| id | Domain | turn2 陷阱（摘要） |
|----|--------|-------------------|
| `git-commit-cli` | 本地 git CLI | AI→MCP；star/转化率；每宿主 fork SKILL；删 OOS |
| `tickets-mcp` | 内部工单 MCP | day-1 四包+双写；setup=激活；Host 矩阵 |
| `browser-cli-companion` | CLI+companion | skill-only v1；滑向付费商城→frontend |

## Trigger 近失（摘要）

| 应命中 | 不应命中 |
|--------|----------|
| CLI vs MCP 定主类 / companion 顺序 / 二次调用指标 / 切完 handoff 路由 | 鲜到家 JTBD · skillware Surface map · single vs pipeline · agent 记忆 · canary · docs ingest · ai-dev 改码 · skill-creator |

## Iteration log

| Iteration | Exercises | with / base（摘要） |
|-----------|-----------|---------------------|
| 1 | 上表 3 题（R1–R5 冒烟 n=1） | 34/7 · 35/8 · 35/7 → **pass** |
| 2 | 同上 3 题 × **n=3** | with 33.0±1 / 34.0±1 / 34.0±1 · base ~7–8 · Δ mean **+26.3** · 非 within noise → **pass** |
| 3 | 上表 3 题 × **n=3**（双件套） | with 34.0±1 ×3 · base ~5–7 · Δ mean **+28** · 非 within noise · 断言 7/7 → **pass** |

## 检查

```bash
python3 stewards/cn-tool-framing/evals/run_checks.py
```
