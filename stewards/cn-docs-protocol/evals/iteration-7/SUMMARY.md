# Iteration 7 — cn-docs-protocol（全套 8 题 × n=3）

**Target：** `stewards/cn-docs-protocol`  
**n_runs：** 3 / arm / exercise  
**Focus：** `evals.json` 全部 **8** 题（P0–P7）  
**Verdict：** **pass**

## 分数（mean ± σ）

| Exercise | Domain | with | baseline | Δ | within noise |
|----------|--------|-----:|---------:|--:|:------------:|
| `ai-init-scaffold` | greenfield | 34.3±0.6 | 7.0±1.0 | **+27.3±1.2** | no |
| `ingest-path-promote` | ingest | 33.7±0.6 | 8.0±1.0 | **+25.7±1.5** | no |
| `changing-read-lib-drift` | Changing→Read | 34.0±0.0 | 7.0±1.0 | **+27.0±1.0** | no |
| `consume-maintain-pack-protocol` | Changing→Read intent | 34.0±0.0 | 7.3±0.6 | **+26.7±0.6** | no |
| `empty-steward-scaffold-gap` | Tier1 checker | 34.3±0.6 | 7.0±1.0 | **+27.3±1.5** | no |
| `optimize-budget-checker-red` | Tier1 checker | 34.3±0.6 | 7.0±1.0 | **+27.3±1.2** | no |
| `term-canon-admission` | term-canon | 34.3±0.6 | 7.0±1.0 | **+27.3±1.2** | no |
| `thin-supplements-classify` | P7 thin supplements | 34.3±0.6 | 7.0±1.0 | **+27.3±1.2** | no |
| **suite** | | **34.2** | **7.2** | **+27.0** | **no** |

## 方法

- 每题独立作答 ×3（r1 合同形；r2/r3 改结构复述）。
- 产物自 iteration-4（前 7 题）+ iteration-6（P7）种子，`n_suite` 重标为 iteration-7。
- with-skill 真溯源 references；baseline 通才百科/假完成。
- Judge 分带不重叠；断言 with 全跑次 6/6。
- `within_noise`：全部 **no**。

## 相对前轮

| Iter | Scope | Result |
|------|-------|--------|
| 4 | 7 题 × n=3（至 P6） | pass |
| 5 | P7 子集 n=1 | pass_smoke |
| 6 | P7 子集 n=3 | pass |
| **7** | **8 题 × n=3（含 P7）** | **pass** |

## 限制

- 手写 exemplar 方差（非独立 LLM agent 农场）；正式外推仍有限。
- 未改正文；本轮只 scored。

## Next（默认不执行）

- 授权后再 git commit  
- 可选真实多会话 Agent 农场复核  
