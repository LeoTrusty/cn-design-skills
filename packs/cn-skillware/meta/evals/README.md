# cn-skillware evals

- `evals.json` — ≥3 异域内容练习 + rubric /35
- `trigger-evals.json` — routing near-misses
- `judge-controls.json` — strong/weak bands
- `run_checks.py` — structural gate
- `iteration-N/` — scored pairs

```bash
python3 packs/cn-skillware/meta/evals/run_checks.py
```

## Iteration log

| N | Status | Note |
|---|--------|------|
| 1 | scaffold | placeholders only |
| 2 | **scored** | R1-P0/P1 smoke；n=1；mean Δ ≈ +24.7 |
| 3 | **scored** | n=3 方差；mean Δ ≈ +24.6；**not within noise** |
| 4 | **scored** | P2 progressive/routing 断言刷新；mean Δ ≈ +26.7 |
| 5 | **scored** | R2 config WHAT/seams；mean Δ ≈ +26.7；trigger `config-overlay-capabilities` |
| 6 | **scored** | n=3 方差（R2）；suite Δ ≈ +25.8；**not within noise** |
