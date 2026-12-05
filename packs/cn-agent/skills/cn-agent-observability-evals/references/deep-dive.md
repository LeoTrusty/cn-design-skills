# Deep dive — observability & evals

## Trajectory minimal schema

```text
run_id | step_i | type | name | status | latency_ms | tokens_in/out | cost | error?
```

Plus links to scrubbed payloads and tool receipts.

## Eval assertion styles

| Style | Good for |
|-------|----------|
| Exact / regex on final | IDs, formats |
| Tool receipt present | Side-effect tasks |
| Rubric checklist | Writing / advice |
| Pairwise preference | Prompt A/B |
| Human spot label | Calibration |

## LLM-as-judge hygiene

- Written rubric; pinned judge model/version
- Blind to which system produced the answer when comparing
- Measure agreement with humans; don't ship on judge alone
- Separate judge cost budget from product agent budget

## From production to suite

1. Capture failure transcript (scrub)
2. Minimize to fixture
3. Add assertion
4. Quarantine if flaky; fix env, don't ignore forever
