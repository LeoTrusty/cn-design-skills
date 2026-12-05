---
name: cn-agent-observability-evals
description: >
  This skill should be used when the user asks about agent observability,
  tracing, evals, offline evaluation, online metrics, regression suites for
  agents, trajectory logs, or measuring agent quality. Design telemetry and
  evaluation loops. Use it whenever this concern is active, even if they do not
  name `cn-agent-observability-evals`.
---

# Observability & evals

You cannot improve what you cannot see. Instrument **trajectories** (steps, tools,
receipts, costs) and run **evals** that catch regressions before users do.
Evals are product tests for non-deterministic systems — imperfect but mandatory.

## When to reach for this

- Shipping or changing prompts, tools, models, or orchestration.
- Debugging "sometimes fails" agent behavior.
- Need online quality / cost / latency dashboards.
- Building golden task suites or LLM-as-judge carefully.

## When NOT to

- Designing the tool schema itself — `cn-agent-tool-protocol`.
- One-off manual demo with no iteration plan — still log locally if cheap.
- Pure infra APM without agent semantics — insufficient alone.

## Clarify first

- **Critical user journeys?** Top N tasks that must not regress.
- **Ground truth available?** Exact match, rubric, human label, pairwise.
- **Privacy?** What can be logged / retained / used in eval sets.
- **Online vs offline?** Shadow traffic, canaries, lab suites.
- **Who owns failures?** Prompt vs tool vs policy vs model.

## The options

| Option | Use when |
|--------|----------|
| **Structured trajectory logs** (default) | Any production agent |
| **Golden task suite** | Stable scenarios with expected outcomes |
| **Rubric / checklist scoring** | Open-ended quality |
| **LLM-as-judge** | Scale grading with calibration |
| **Human review sampling** | High-stakes / calibration |
| **Online metrics** | Latency, cost, success, tool error, thumbs |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Exact match evals | Clear pass/fail | Brittle to wording | Prefer receipt/outcome checks |
| LLM judge | Scales | Bias, drift, cost | Calibrate vs humans; pin judge model |
| Huge suite | Coverage feeling | Slow CI; flaky | Curate hard cases; quarantine flakes |
| Logs everything | Debuggability | PII / cost | Redact; sample; TTL |
| Thumbs only | Easy signal | Sparse / biased | Pair with task success metrics |

## Behavior under stress

- **Telemetry stalls the loop:** tracing blocks tool/LLM. *Mitigate:* emit
  async; flush on turn/process end; never piggyback product log defaults for
  full prompt traces (separate privacy gate).
- **Wrong blame via message text:** brittle string match. *Mitigate:* stable
  error codes across validate / execute / inject / loop-fingerprint spans.
- **Multi-agent lineage missing:** cannot audit who delegated what.
  *Mitigate:* log parent/child edges as metadata events (not model-visible).
- **Quality regressions ship unseen.** *Mitigate:* online eval + **bad-trace →
  dataset** regression gate blocking release.

- **Flaky evals:** CI red/green noise. *Mitigate:* deterministic seeds where
  possible; retry budgets; separate flaky lane.
- **Goodhart:** optimize judge score, hurt users. *Mitigate:* outcome metrics +
  human samples; multiple rubrics.
- **Missing tool spans:** can't tell if tool or model failed. *Mitigate:*
  trace each propose → auth → execute → receipt.
- **PII in traces:** compliance incident. *Mitigate:* redaction pipeline before
  store; eval sets scrubbed.
- **Silent quality drop after model swap:** *Mitigate:* canary + suite gate.

**Monitor:** task success rate, steps/task, tool error %, p95 latency, $/task,
eval suite pass rate, human disagreement with judge.

## How to apply

1. Define success events per critical journey (binary when possible).
2. Log trajectories with run id, steps, tools, costs, outcomes.
3. Build a small golden suite first; expand from production failures.
4. Gate prompt/tool/model changes on suite + canary.
5. Sample human review; calibrate any LLM judge.
6. Provider notes → `references/providers/<server|local>.md`.
7. Decision table in the answer.

## Dos and don'ts

**Do**
- Prefer outcome/receipt assertions over prose similarity alone.
- Version eval sets with the product.
- Track cost and latency beside quality.
- Keep a "hall of fame" of real failure transcripts (scrubbed).

**Don't**
- Don't ship agent changes with zero regression checks.
- Don't trust uncalibrated LLM judges for release gates alone.
- Don't log secrets or raw PII "for debug forever".
- Don't chase 100% suite coverage before instrumenting production.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Critical journeys count | Suite size target |
| Inter-rater agreement | Judge viability |
| $/eval run | CI frequency |
| Production volume | Sampling rates |
| Regression escape rate | Suite gaps |

## Choosing a provider

Default generic. Hosted telemetry vs local debug → provider files.

## Related building blocks

- `cn-agent-orchestration` — *produces* trajectories to score
- `cn-agent-runtime-cost` — *shares* cost dimensions
- `cn-agent-tool-protocol` — *receipts* as eval anchors
- `cn-agent-permissions-sandbox` — *audit* privileged paths
- `cn-agent-typed-judgment` — *calibrate* gate thresholds on labeled sets

## References

- `references/providers/generic.md`
- `references/providers/server.md`
- `references/providers/local.md`
- `references/deep-dive.md`
