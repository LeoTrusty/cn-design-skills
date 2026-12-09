# Iteration 3 — cn-docs-protocol（P6 term-canon 落地冒烟）

**Target：** `stewards/cn-docs-protocol`（用户指定续跑；distill P6 交接）  
**n_runs：** 1  
**Judge：** strong/weak 分带不重叠（校准探针 ~34 vs ~9）  
**Verdict：** **pass_smoke**

## 分数

| Exercise | Domain | with | base | Δ | 断言 with |
|----------|--------|-----:|-----:|--:|----------|
| `term-canon-admission` | term-canon / 准入防膨胀 | 35 | 7 | +28 | 6/6 |

本轮 **子集**：只测 P6 新题。套件其余 id 未复测（仍保留在 `evals.json`，≥3 异域合规）。

## 差距归因

- with-skill：短环 + `term-canon` / `tiers` / `anti-patterns` G；standing 指针-only；营销/WIP 拒收；概念≠译法；turn2 delta only。  
- baseline：目录=升格、AGENTS 贴全表、覆盖率养词、双语双写定义、词条抄进 steward —— 命中 weak。

## 限制

- n=1 冒烟；非 LLM 批量 / 非 n≥3 方差。  
- 未重跑 iteration-1/2 全套。

## Next（默认不执行）

- 升 n≥3 或复测全套  
- 授权后再 git commit  
