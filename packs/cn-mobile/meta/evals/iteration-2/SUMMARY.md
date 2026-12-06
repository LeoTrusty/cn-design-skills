# Iteration 2 — scored (post-distill contracts)

## Calibration

`judge-controls.json`: strong ≈32 / weak ≈6 — bands disjoint (weak≤14 / strong≥28).

Baselines are **competent no-skill** (not strawman): outbox/LWW instincts, rough budgets, trap rejection — but no pack tables / TTID·TTFD / composition.

## Results (/35)

| Exercise | with-skill | baseline | Δ |
|----------|------------|----------|---|
| `offline-notes` | 33 | 20 | +13 |
| `consumer-feed` | 32 | 19 | +13 |
| `api-layer-catalog-trap` | 29 | 17 | +12 |
| **mean** | **31.3** | **18.7** | **+12.7** |

All with-skill > baseline. Δ aligned with frontend scored rounds (~+10–12), not the prior strawman Δ≈+28.

## What this round locked

- Edge API **catalog + Interaction map** even when BFF=skip  
- Cold start **TTID/TTFD** (RN **TTR/TTI**); crash SDK not deferred  
- **Cache-tier** map; staleTime ≠ gcTime  
- Trap: prose “facade / BFF=YAGNI” without tables fails

## Artifacts

Per exercise: `with_skill.md` + `baseline.md`; scores in `verdict.json` (`status: scored`).
