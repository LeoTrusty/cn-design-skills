# cn-skillware iteration-5 SUMMARY（R2 config capabilities）

| Case | Domain | with_skill | baseline | Δ | 断言 with |
|------|--------|------------:|---------:|--:|----------|
| toy-skill-md-trap | EngOps pipeline | 35 | 8 | +27 | 6/6 |
| prompt-only-gate-trap | Evidence/QA | 32 | 6 | +26 | 6/6 |
| boss-pipeline-smoke | Marketplace pipeline | 35 | 8 | +27 | 10/10 |
| **mean** | | **34.0** | **7.3** | **+26.7** | |

Focus: distill R2 后钉住 **WHAT A–D**、**lifecycle seam ≠ host Stop hook**、**customize.toml vs 域内 overlay**、双模 A。  
套件：3 个不同产品案例全测。n=1 落地冒烟。Verdict: **pass**。

Judge 校准：strong≈34 ∈[28,35]；weak≈8 ∈[6,16]；分带不交。

## Next

- 可选再升 n≥3（含新 config 断言）  
- commit 仅当用户授权  
