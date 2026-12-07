# Iteration 2 — scored（distill r5 · Gherkin 内置）

## Result

| Exercise | Domain | with-skill | baseline | Δ | 断言 with |
|----------|--------|------------:|---------:|--:|----------|
| `xian-dao-jia-framing` | B2C 生鲜完单 | **34**/35 | **11**/35 | **+23** | 8/8 |
| `linli-clinic-booking` | 本地诊所预约 | **34**/35 | **10**/35 | **+24** | 8/8 |
| `feikong-agent-framing` | 内部报销助手 | **34**/35 | **10**/35 | **+24** | 8/8 |

套件：**3** 个不同产品案例（合规 ≥3）。本轮新增断言：handoff 前 **内置声明式 Feature**（`cn-product-gherkin`）。

## 异域是否成立

| id | 主演员 | 主工作 | 为何不是换皮 |
|----|--------|--------|--------------|
| xian-dao-jia | 消费者 | 浏览→支付完单 | 零售电商 |
| linli-clinic | 居民 + 医生 | 预约→到诊核销 | 本地服务履约 |
| feikong-agent | 员工/经理/财务 | 报销草稿→审批 | 内部 ops + agent handoff |

## Judge 校准

strong ≈ 34 ∈ [28,35]；weak ≈ 10–11 ∈ [5,16]；分带不重叠 → scored 有效。  
strong 信号新增：内置 Feature + 引用 `cn-product-gherkin`；weak 含「仅 As-a / Cucumber 套件当证明」。

## 判定

**pass**：套件 ≥3 异域；三题均 with > base；落地断言 8/8（含内置 Gherkin）。

## 限制

- **n=1** / 题（未跑 ≥3 方差）。
- baseline 为对比写作的无 skill 臂。

## Next

1. 升 n≥3 方差。  
2. 负空间：确认 journey / OOS / Stress 合同块未被 Gherkin 段落挤掉（本轮轻量闸通过）。
