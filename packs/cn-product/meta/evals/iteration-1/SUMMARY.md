# Iteration 1 — scored（distill r1–r4 · ≥3 异域套件）

## Result

| Exercise | Domain | with-skill | baseline | Δ | 断言 with |
|----------|--------|------------:|---------:|--:|----------|
| `xian-dao-jia-framing` | B2C 生鲜完单 | **34**/35 | **12**/35 | **+22** | 8/8 |
| `linli-clinic-booking` | 本地诊所预约 | **34**/35 | **11**/35 | **+23** | 8/8 |
| `feikong-agent-framing` | 内部报销助手 | **34**/35 | **11**/35 | **+23** | 8/8 |

套件：**3** 个不同产品案例（合规 ≥3）。

## 异域是否成立

| id | 主演员 | 主工作 | 为何不是换皮 |
|----|--------|--------|--------------|
| xian-dao-jia | 消费者 | 浏览→支付完单 | 零售电商 |
| linli-clinic | 居民 + 医生 | 预约→到诊核销 | 本地服务履约 |
| feikong-agent | 员工/经理/财务 | 报销草稿→审批 | 内部 ops + agent handoff |

## Judge 校准

strong ≈ 34 ∈ [28,35]；weak ≈ 11–12 ∈ [5,16]；分带不重叠 → scored 有效。

## 判定

**pass**：套件 ≥3 异域；三题均 with > base；落地断言 8/8。

## 限制

- **n=1** / 题（未跑 ≥3 方差）。
- baseline 为对比写作的无 skill 臂。

## Next

1. 升 n≥3 方差。  
2. 其他仍单题的 pack（如 cn-delivery）下次 skill-evals 须先补满 ≥3 异域。  
3. 授权后再 commit（含 `meta/skill-evals` 硬闸变更）。
