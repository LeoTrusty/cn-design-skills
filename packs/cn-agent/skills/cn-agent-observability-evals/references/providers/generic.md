# Generic — observability & evals

## Defaults

- Every run has an id; every step is typed (model | tool | auth | user).
- Store: inputs digests, outputs digests or scrubbed text, latency, tokens, $.
- Golden suite: start with 10–30 critical tasks; assert outcomes/receipts.
- Gate releases on suite; investigate flakes instead of deleting hard cases.
- Online: success, tool error, p95 latency, $/success, thumbs.
- Redact secrets/PII before durable log or eval export.

## Anti-patterns

- Only logging final assistant text.
- Eval = "LLM says score 7/10" with no rubric or calibration.
- Blocking all ships on a flaky 500-case suite.
