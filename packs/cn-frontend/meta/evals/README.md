# cn-frontend evals

## Artifacts

| File | Role |
|------|------|
| `evals.json` | Multi-turn design exercises + /35 rubric |
| `trigger-evals.json` | Should / should-not skill routing (oracle: `../OWNERSHIP.pack.md`) |
| `judge-controls.json` | Strong/weak pair to calibrate an LLM judge before scoring |

## Rubric (7 × 0–5 = /35)

`clarify_first` · `quantified_budgets` · `tradeoff_articulation` · `failure_degraded_ux` · `pivot_on_constraint` · `concrete_ui_contract` · `composition`

## How to run (agent-driven)

1. **Calibrate** — grade both arms in `judge-controls.json`; bands must separate.
2. **Multi-turn** — deliver `turns[]` sequentially; do not paste all turns at once.
3. **Arms** — with pack skills loaded vs baseline without; optional prior skill version as regression baseline.
4. **Variance** — ≥3 runs/arm; report mean ± stddev.
5. Record under `iteration-N/SUMMARY.md` when you run a real iteration (not shipped until executed).

## Deterministic checks

```bash
python3 packs/cn-frontend/meta/evals/run_checks.py
```

Validates eval JSON shape, trigger coverage, judge-control bands, skill
scaffold integrity, orchestrator routes, manifests, and that `iteration-1`
recorded with-skill > baseline.

## Iteration log

| Iteration | Exercise | with-skill | baseline | Δ |
|-----------|----------|------------|----------|---|
| 1 | `client-vs-server-trap` | 31/35 | 19/35 | +12 |
| 2 | trap hardened / admin / mfe (mean) | 30.7 | 19.7 | +11 |
| 3 | dual-track / edge-seo / zones-hydrate (mean) | — | — | +10 |

Post-distill（接口交互层 catalog/interaction map）：`evals.json` 已加强 commerce/admin 断言并新增 `api-layer-catalog-trap`；下次 scored run 前刷新 with-skill arms。
