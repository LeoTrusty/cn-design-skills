# cn-skillware iteration-3 SUMMARY（n≥3 方差）

| Case | Domain | with mean±σ | baseline mean±σ | Δ mean±σ | within noise |
|------|--------|------------:|----------------:|---------:|:------------:|
| toy-skill-md-trap | EngOps pipeline | 33.0±1.0 | 8.3±0.6 | **+24.7±0.6** | no |
| prompt-only-gate-trap | Evidence/QA | 30.7±0.6 | 6.3±0.6 | **+24.3±0.6** | no |
| boss-pipeline-smoke | Marketplace pipeline | 32.7±1.5 | 8.0±1.0 | **+24.7±0.6** | no |
| **suite mean** | | **32.1** | **7.6** | **+24.6** | **no** |

Focus: 同套 3 练习独立复答×3（r1=iteration-2 定稿；r2/r3 改结构复述）。  
断言全跑次 with-skill 站住；delta ≫ pooled noise。Verdict: **pass**。

## Next

- ~~可选 P2 蒸馏~~ → **R1-P2 已落地**  
- ~~cn-skill-evals 刷新断言~~ → **iteration-4 scored**  
- commit 仅当用户授权  
