# cn-mobile evals

## Artifacts

| File | Role |
|------|------|
| `evals.json` | Multi-turn design exercises + /35 rubric |
| `trigger-evals.json` | Should / should-not skill routing (oracle: `../OWNERSHIP.pack.md`) |
| `judge-controls.json` | Strong/weak pair to calibrate an LLM judge before scoring |
| `run_checks.py` | Deterministic scaffold / JSON / coverage checks |

## Rubric (7 × 0–5 = /35)

`clarify_first` · `quantified_budgets` · `tradeoff_articulation` · `failure_degraded_ux` · `pivot_on_constraint` · `concrete_ui_contract` · `composition`

## How to run (agent-driven)

1. **Calibrate** — grade both arms in `judge-controls.json`; bands must separate.
2. **Multi-turn** — deliver `turns[]` sequentially; do not paste all turns at once.
3. **Arms** — with pack skills loaded vs baseline without; optional prior skill version as regression baseline.
4. **Variance** — ≥3 runs/arm; report mean ± stddev.
5. Record under `iteration-N/SUMMARY.md` when you run a real scored iteration.

## Deterministic checks

```bash
python3 packs/cn-mobile/meta/evals/run_checks.py
```

## Seeded exercises (from smoke)

| Eval id | Smoke / design seed |
|---------|---------------------|
| `offline-notes` | `docs/design/smoke-offline-notes.md` |
| `consumer-feed` | `docs/design/smoke-consumer-feed.md` |

`iteration-1/` holds **with-skill seed answers** for those + key traps. Full baseline-scored verdict is **pending** until a judged run.

Post-distill (BFF/API catalog、TTID/TTFD、缓存边界、分栈冷启动)：`evals.json` assertions + `api-layer-catalog-trap` 已加；`iteration-1` seed 答案尚未全量重写——下次 scored run 前应对照新断言刷新 with-skill arms。

## Iteration log

| Iteration | Status |
|-----------|--------|
| 1 | Seeded with-skill artifacts; baseline + /35 scores TBD |
| 2 | **Scored** mean with 31.3 / baseline 2.7 (Δ +28.7): `offline-notes`, `consumer-feed`, `api-layer-catalog-trap` |
