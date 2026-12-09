# Iteration 6 — cn-docs-protocol（P7 × n=3）

**Target：** `stewards/cn-docs-protocol`  
**n_runs：** 3 / arm  
**Focus：** `thin-supplements-classify`（P7 薄补）  
**Verdict：** **pass**

## 分数（mean ± σ）

| Exercise | Domain | with | baseline | Δ | within noise |
|----------|--------|-----:|---------:|--:|:------------:|
| `thin-supplements-classify` | common-kind / decision_root / write-point | 34.3±0.6 | 7.0±1.0 | **+27.3±1.2** | no |

## 方法

- 独立作答 ×3（r1 合同形；r2/r3 改结构复述）。
- with-skill 真溯源 `tiers` / `config-min` / `lifecycle` / `changing-read` / `anti-patterns`。
- baseline：新建 Runbook 类型、塞 AGENTS、缺 ADR=gap、Map=promote。
- 断言 with 全跑次 6/6；`within_noise` = no。

## 相对 iteration-5

| | iter-5 | iter-6 |
|--|--------|--------|
| n | 1（冒烟） | **3** |
| result | pass_smoke | **pass** |

未复测其余 7 题（勿报全套再验证）。

## 限制

- 手写 exemplar 方差（非独立 LLM agent 农场）。

## Next（默认不执行）

- 全套 8 题 × n=3 回归  
- 授权后再 git commit  
