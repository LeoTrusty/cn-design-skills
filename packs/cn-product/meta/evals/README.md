# cn-product evals

蒸馏 r1–r4 落地后的路由近失 + **≥3 异域**内容练习。iteration-1 已 scored。

## 文件

| 文件 | 作用 |
|------|------|
| `trigger-evals.json` | 应触发 / 不应触发。Oracle：`../OWNERSHIP.pack.md` |
| `evals.json` | `/35` rubric + 3 个不同产品案例 |
| `judge-controls.json` | strong/weak 分带 |
| `run_checks.py` | JSON 形状、近失、≥3 异域、with>base |
| `iteration-1/` | 三题 with-skill / baseline + `verdict.json` |

## Rubric（7 × 0–5 = /35）

`clarify_first` · `quantified_budgets` · `tradeoff_articulation` · `failure_design` · `pivot_on_constraint` · `concrete_product_contract` · `composition`

## 产品案例套件

| id | Domain |
|----|--------|
| `xian-dao-jia-framing` | B2C 生鲜完单 |
| `linli-clinic-booking` | 本地诊所预约到诊 |
| `feikong-agent-framing` | 内部报销审批助手 |

## Trigger 近失

| 问法 | 应路由 |
|------|--------|
| 无方案问题句 / 滩头 / 反人群 | `cn-product-problem-framing` |
| RAT / 证据阶梯 | `cn-product-hypothesis-register` |
| 完单率分子分母 | `cn-product-outcome-metrics` |
| 旅程空错拒 | `cn-product-journey-priority` |
| MVP + 具名 OOS | `cn-product-mvp-cut` |
| 规则 / 关键例子（先别 Gherkin） | `cn-product-example-mapping` |
| 打包给设计包 | `cn-product-handoff` |
| Cucumber step / React memo / canary 权重 | **不触发**本 pack |

## Iteration log

| Iteration | Exercises | with / base（摘要） |
|-----------|-----------|---------------------|
| 1 | 上表 3 题 | 34/12 · 34/11 · 34/11（皆 with>base，断言 8/8） |

## 检查

```bash
python3 packs/cn-product/meta/evals/run_checks.py
```
