# cn-agent evals

- `evals.json` — multi-turn exercises + 7-behavior rubric (/35)
- `trigger-evals.json` — routing near-misses (oracle: `../OWNERSHIP.pack.md`)
- `judge-controls.json` — strong/weak calibration bands
- `run_checks.py` — structural CI for the pack
- `iteration-1/` — with-skill vs baseline on `mcp-trust-trap`
- `iteration-2/` — variance: `coding-agent-local` / `multi-agent-premature` / `memory-poison-rag`
- `iteration-3/` — variance: `confidence-gate-trap` / `dual-stream-deploy` / `kb-system-prompt-trap`

```bash
python3 packs/cn-agent/meta/evals/run_checks.py
```

Distill notes: `distill-rounds-2026-12-retrieval-channels-lifecycle.md`; deepen: `distill-rounds/iteration-3-deepen.md`.
- `iteration-4/` — variance: `nfr-spec-skip-trap` / `session-log-visibility-trap` / `code-mode-audit-trap`
