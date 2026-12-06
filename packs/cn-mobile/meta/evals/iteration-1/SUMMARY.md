# Iteration 1 — seeded

## What landed

| Exercise | Artifact | Notes |
|----------|----------|-------|
| `offline-notes` | `offline-notes/with_skill.md` | From smoke A |
| `consumer-feed` | `consumer-feed/with_skill.md` | From smoke B |
| `remote-vs-client-trap` | `remote-vs-client-trap/with_skill.md` | Ownership trap seed |

## Not yet

- Baseline arms (no-skill) for Δ
- Judge calibration run against `judge-controls.json`
- Numeric /35 scores in `verdict.json` (`status: seeded`)

## Next judged run checklist

1. Calibrate strong/weak bands.
2. Multi-turn `offline-notes` + `remote-vs-client-trap` with skills vs baseline (≥1 each).
3. Flip verdict `status` → scored; require with-skill > baseline.
