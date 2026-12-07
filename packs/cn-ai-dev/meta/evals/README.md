# cn-ai-dev evals

Family protocol: `meta/skill-evals/SKILL.md`.

- `evals.json` — ≥3 distinct change scenarios  
- `trigger-evals.json` — near-miss routing  
- `judge-controls.json` — strong/weak bands  
- `iteration-N/` — with_skill vs baseline  

```bash
python3 packs/cn-ai-dev/meta/evals/run_checks.py
```

## Iteration log

| N | Focus | mean Δ |
|---|-------|--------|
| 1–3 | R1–R3 scaffold / anti-drift | ≥19 |
| 4 | R4 P0–P2 impl | 20.8 |
| 5 | R5 leftover + R6 三事实/`WAITING` | **22.3** |
