# tool-framing distill log

过程仓。ACCEPT 只落到 `../../references/`；本目录文件 **不**进 framing 读集。

| Round | Focus | Validate | Status |
|-------|-------|----------|--------|
| R1 | 表面分类 + When NOT | [validate-r1-surfaces.md](./validate-r1-surfaces.md) | **Landed** |
| R2 | 复合表面 | [validate-r2-compound.md](./validate-r2-compound.md) | **Landed** |
| R3 | DevTool 切刀 | [validate-r3-cut.md](./validate-r3-cut.md) | **Landed** |
| R4 | 工具口径指标 | [validate-r4-metrics.md](./validate-r4-metrics.md) | **Landed** |
| R5 | handoff 路由 + 边界 | [validate-r5-handoff.md](./validate-r5-handoff.md) | **Landed** |

入口：`meta/skill-distill`（目标写 `stewards/cn-tool-framing`）。

## R1（Landed）

| 文件 | 内容 |
|------|------|
| `sources-r1.md` / `visited-urls.md` | 原料索引 |
| `claims-r1.jsonl` | 原子 claim |
| `validate-r1-surfaces.md` | ACCEPT/REJECT/DEFER + 已落地摘要 |

正文：`references/surface-classes.md`（三问、七类含 Companion、可跑对照、who×known 捷径、When NOT）。未 commit。

## R2（Landed）

| 文件 | 内容 |
|------|------|
| `sources-r2.md` / `visited-urls-r2.md` | 定向检索原料 |
| `claims-r2.jsonl` | 原子 claim |
| `validate-r2-compound.md` | ACCEPT/REJECT/DEFER + 已落地摘要 |

正文：`references/compound-surfaces.md`（铁律、顺序表、Companion/Plugin 分工、一路径 MVP）。承接 R1 C16。未 commit。

## R3（Landed）

| 文件 | 内容 |
|------|------|
| `sources-r3.md` / `visited-urls-r3.md` | 切刀原料 |
| `claims-r3.jsonl` | 原子 claim |
| `validate-r3-cut.md` | ACCEPT/REJECT/DEFER + 已落地摘要 |

正文：`references/cut-heuristics.md`（一动词、核心流、OOS 三元组、可跑、appetite、工具地板）。二次调用卡 → R4。未 commit。

## R4（Landed）

| 文件 | 内容 |
|------|------|
| `sources-r4.md` / `visited-urls-r4.md` | TTFV / 二次调用 / 虚荣闸原料 |
| `claims-r4.jsonl` | 原子 claim |
| `validate-r4-metrics.md` | ACCEPT/REJECT/DEFER + 已落地摘要 |

正文：`references/metrics-tool.md`（分层、第一价值≠setup、按类指标卡、写法合同）。handoff 路由 → R5。未 commit。

## R5（Landed）

| 文件 | 内容 |
|------|------|
| `sources-r5.md` / `claims-r5.jsonl` | 本仓 OWNERSHIP + product-handoff 形 |
| `validate-r5-handoff.md` | ACCEPT/REJECT/DEFER + 已落地摘要 |

正文：`references/handoff-targets.md` + 同步 `assets/handoff-template.md`。  
**计划轮次 R1–R5 全部 Landed。** 未 commit。  
Evals：套件 OK；**iteration-1** n=1 pass；**iteration-2** n=3 pass（suite Δ mean ≈ +26.3，非 within noise）。
