# Generic — typed judgment

## Defaults

- Deterministic rules before any model call.
- Typed outputs only: finite choice, ordered score, calibrated yes/no probability.
- Host maps outputs → allow/ask/deny or route/review; never executes inside the judge.
- Timeout/5xx → ask or deny for consequential paths (never allow).
- Batch related questions on one state.
- Maintain a labeled set; retune thresholds; pin judge model version.

## Anti-patterns

- Free-form "should we?" essays as the gate.
- Confidence as a permission substitute.
- Fail-open on irreversible tools when the judge is down.
