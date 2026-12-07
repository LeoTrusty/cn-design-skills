# cn-delivery evals（最小集）

蒸馏 r1 落地后的路由近失 + 一条内容断言。iteration-1 已 scored。

## 文件

| 文件 | 作用 |
|------|------|
| `trigger-evals.json` | 应触发 / 不应触发。Oracle：`../OWNERSHIP.pack.md` |
| `evals.json` | `/35` rubric + 练习 `xian-dao-jia` |
| `judge-controls.json` | strong/weak 分带 |
| `run_checks.py` | JSON 形状、近失、断言关键词、iteration-1 with>base |
| `iteration-1/` | with-skill / baseline 臂 + `verdict.json` |

## Rubric（7 × 0–5 = /35）

`clarify_first` · `quantified_budgets` · `tradeoff_articulation` · `failure_design` · `pivot_on_constraint` · `concrete_delivery_contract` · `composition`

## Trigger 近失

| 问法 | 应路由 |
|------|--------|
| 金丝雀流量权重 / 停量 | `cn-delivery-progressive-delivery` |
| 应用内 A/B 哈希分桶 | **不触发**本 pack（归 FE/mobile feature flags） |
| CRITICAL / WARN 门禁 | `cn-delivery-ci-gates` |
| 全绿能否上生产、谁能晋升 | `cn-delivery-env-promotion` |
| 服务的部署频率 / CFR 预算 | `cn-delivery-dora-budget` |
| 用 DORA 给平台团队打分 | `cn-delivery-scaling-evolution` |

## Iteration log

| Iteration | Exercise | with-skill | baseline | Δ |
|-----------|----------|------------:|---------:|--:|
| 1 | `xian-dao-jia` | 35/35 | 13/35 | +22 |

断言：with-skill 8/8；baseline 约 0 pass。详情见 `iteration-1/SUMMARY.md`。

## 检查

```bash
python3 packs/cn-delivery/meta/evals/run_checks.py
```
