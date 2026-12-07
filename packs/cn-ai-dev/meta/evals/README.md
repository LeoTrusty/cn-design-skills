# cn-ai-dev evals

Family protocol: `meta/skill-evals/SKILL.md`.

- `evals.json` — ≥3 distinct change scenarios  
- `trigger-evals.json` — near-miss routing  
- `judge-controls.json` — strong/weak bands  
- `iteration-N/` — with_skill vs baseline  

```bash
python3 packs/cn-ai-dev/meta/evals/run_checks.py
```
