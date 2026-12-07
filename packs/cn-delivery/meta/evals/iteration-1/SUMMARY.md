# Iteration 1 — scored（distill r1）

## Result

| Exercise | with-skill | baseline | Δ |
|----------|------------:|---------:|--:|
| `xian-dao-jia` | **35**/35 | **13**/35 | **+22** |

断言：`with-skill` **8/8**；`baseline` 约 **0 pass / 3 partial / 5 fail**。

## Arms

| Arm | Artifact | Notes |
|-----|----------|-------|
| with-skill | `xian-dao-jia/with_skill.md` | 来自 `docs/design/xian-dao-jia-eval-r1.md`；heading provenance 引用 `cn-delivery-*` |
| baseline | `xian-dao-jia/baseline.md` | 无 pack；工具名先行；绿构建≈上线；蓝绿默认；DORA 也打平台 |

## 分数拆解

| Behavior | with | base | 主要差距 |
|----------|-----:|-----:|----------|
| clarify_first | 5 | 2 | 具名 OOS / 旅程空错拒 |
| quantified_budgets | 5 | 1 | 吞吐·稳定表；初值待测；禁平台 DORA 打分 |
| tradeoff_articulation | 5 | 2 | Decision \| Solves \| Worsens \| Change it when… |
| failure_design | 5 | 2 | Stress 表；回滚单位；forward-fix |
| pivot_on_constraint | 5 | 3 | turn2 只改 BG 禁令 + 密钥可拆 |
| concrete_delivery_contract | 5 | 2 | CRITICAL/WARN；canary 退出；marker；晋升 ACL |
| composition | 5 | 1 | 真引用积木 vs 百科流水线 |

## 判定

`with-skill > baseline`（+22）。蒸馏落地的默认句在内容臂上可测到；baseline 仍会把绿流水线、蓝绿容量、平台 DORA、密钥绑镜像混在一起。

## 限制

- **n=1**（未跑 ≥3 方差）。
- baseline 为本轮对比写作的无 skill 臂，不是独立子代理会话 ID。
- 未单独跑 trigger 人工点选（`run_checks.py` 已锁近失路由）。

## Next

1. 可选：再跑 2 次 with-skill / baseline 取 mean±stddev。  
2. 真实项目点名工具后再加 provider 映射 eval。  
3. 用户若要 commit，带上 `meta/evals/` + distill land 变更。
