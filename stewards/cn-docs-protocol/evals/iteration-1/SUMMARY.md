# Iteration 1 — cn-docs-protocol（P0–P3 落地冒烟）

**Target：** `stewards/cn-docs-protocol`  
**n_runs：** 1  
**Judge：** strong/weak 分带不重叠（校准探针 ~34 vs ~10）  
**Verdict：** **pass**

## 分数

| Exercise | Domain | with | base | Δ | 断言 with |
|----------|--------|-----:|-----:|--:|----------|
| `ai-init-scaffold` | AI bootstrap lifecycle | 35 | 7 | +28 | 6/6 |
| `ingest-path-promote` | ingest / promote | 34 | 7 | +27 | 6/6 |
| `changing-read-lib-drift` | Changing→Read + drift | 34 | 7 | +27 | 6/6 |

套件：**3** 个不同治理案例（≥3 合规）。Mean Δ ≈ **27.3**。

## 差距归因

- with-skill：短环 + `lifecycle`/`tiers`/`changing-read`/`anti-patterns` 标题溯源；turn2 只改受影响决策。  
- baseline：百科补全 / 目录=协议 / R0 灌全集 —— 命中 weak 信号，composition 低。

## 限制

- n=1 冒烟；正式方差需 n≥3。  
- 未跑真实多会话 Agent；产物为协议形作答 + 人工 rubric。

## Next（默认不执行）

- 升 n≥3；可选 `verify-doc-budgets` 机检脚本  
- 授权后再 git commit  
- 同步 `cn-tool-framing` trigger 中「docs 面未建」过时注（若仍存在）
