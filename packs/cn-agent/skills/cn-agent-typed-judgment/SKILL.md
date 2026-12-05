---
name: cn-agent-typed-judgment
description: >
  This skill should be used when the user asks about typed judgment, System One,
  Jev, choice/score/noul, confidence-gated tool calls, cheap classifiers in an
  agent harness, model routing by judgment, RAG verify/rerank gates, or stop/
  completion hooks that return calibrated probabilities. Design host-owned
  allow/ask/deny (and route) decisions powered by typed questions. Use it
  whenever this concern is active, even if they do not name
  `cn-agent-typed-judgment`.
---

# Typed judgment

Use a **narrow, typed judgment model** (choice / score / boolean-with-calibrated-
probability) for grey-zone decisions inside the harness. The host still owns
thresholds, side effects, permissions, and idempotency. This is not a prose LLM
and not a substitute for deterministic allowlists.

Keep this file vendor-neutral. Named commercial System One stacks →
`references/providers/jev.md`.

## When to reach for this

- Tool-call risk gate before execute (after hard allow/deny rules).
- Journey / queue / model routing with a review band.
- RAG chunk filter, citation verify, claim-vs-evidence checks.
- Stop / completion / stuck detection hooks.
- Cheap batch labeling, guardrail screens, CI semantic gates.

## When NOT to

- Exact arithmetic, date validation, ACL math — **code**.
- Authorizing tools solely because confidence is high — still
  `cn-agent-permissions-sandbox`.
- Open-ended generation / planning essays — main agent LLM.
- Full KB indexing design — `cn-agent-retrieval` (judgment only gates results).

## Clarify first

- **Decision type?** Finite menu (choice), intensity (score), or calibrated yes/no.
- **Failure default?** On timeout/5xx → ask or deny (never fail-open on irreversible).
- **Calibration set?** Your labeled JSONL — do not treat vendor confidence as accuracy.
- **Where in the loop?** Pre-tool, post-retrieve, stop hook, router, ingress guard.
- **Batching?** Multiple questions on one `state` when related (latency/$).

## The options

| Option | Use when |
|--------|----------|
| **Deterministic rules first** (always) | Paths, amounts, roles, regex — no model |
| **Typed judgment on grey zone** (default) | Semantic risk / route / verify |
| **allow / ask / deny ladder** | Irreversible or policy-sensitive actions |
| **Route + review band** | Triage / model pick with human fallback |
| **Verify / noul on claims** | RAG faithfulness, completion lies |
| **Batch multi-question one call** | Same state, many facets |
| **Full prose LLM as judge** | Only if typed contract cannot express the job |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Rules only | Cheap, exact | Misses semantic abuse | Grey zone grows |
| Typed judgment gates | Calibrated, structured, cheap vs big LLM | Needs thresholds + eval set | Escape rate high → tighten or HITL |
| Big LLM free-form judge | Flexible wording | Cost, drift, hard to gate | Prefer typed contract |
| Fail-open on judge error | Uptime theater | Safety incidents | Never for L2+ actions |
| Confidence as permission | Feels smart | Confused deputy | Confidence ≠ authority |

## Behavior under stress

- **Uncalibrated thresholds:** high confidence, wrong call. *Mitigate:* own JSONL;
  tune `minConfidence` vs review rate.
- **Judge outage / timeout:** *Mitigate:* safe default (ask/deny); circuit breaker.
- **Prompt injection in state:** tool output steers the gate. *Mitigate:* pass raw
  tool call strings; screen context; pair with `cn-agent-prompt-channels`.
- **Stale decision:** state changed after judgment. *Mitigate:* re-check host state
  before apply (route still eligible; tool still allowed).
- **Using judgment to skip HITL:** *Mitigate:* risk tiers still require human for L2.

**Monitor:** allow/ask/deny rates, review rate, judge latency/$, disagreement with
humans, escape incidents after allow.

## How to apply

1. List harness decision points (route, tool gate, retrieve filter, stop, model pick).
2. For each: write deterministic pre-checks; leave only grey zone to judgment.
3. Pick question types (choice/score/noul); batch related ones.
4. Define thresholds → allow/ask/deny or route/review; pin model version.
5. On transport failure → safe default; log state digest + probs + action.
6. Calibrate on labeled set; gate releases with evals.
7. Provider → `jev.md` only when that stack is named; else `generic.md`.
8. **API last:** optional final map to Jev MCP/SDK (see `jev.md`); never lead with
   tool catalogs. This pack does not deep-document jev-mcp.
9. Decision table in the answer.

## Dos and don'ts

**Do**
- Keep side effects in host code after the typed answer.
- Pin judgment model versions; upgrade via eval set.
- Prefer one multi-question call over many round-trips.
- Log enough to recalibrate thresholds.

**Don't**
- Don't let judgment invent new tools or rewrite allowlists.
- Don't ask judgment to compute totals / validate schemas.
- Don't fail-open irreversible actions when the judge errors.
- Don't treat confidence as authorization.
- Don't turn architecture drafts into jev-mcp tool menus; bind APIs only at the end.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Review rate vs accuracy | Threshold tuning |
| $/1k judgments | When to batch / when rules suffice |
| p95 judge latency | Sync gate vs async |
| Escape rate after allow | Tighten or add HITL |
| Human disagreement % | Recalibrate or change questions |

## Choosing a provider

Default `generic.md`. Named vendor System One (e.g. Jev) → `jev.md`.

## Related building blocks

- `cn-agent-permissions-sandbox` — *owns* allowlist/HITL; judgment fills grey zone
- `cn-agent-orchestration` — *hooks* stop / next-focus / stuck detection
- `cn-agent-retrieval` — *uses* filter / verify / rerank judgments
- `cn-agent-runtime-cost` — *routes* cheap judge vs large model
- `cn-agent-prompt-channels` — *keeps* judge inputs as data
- `cn-agent-observability-evals` — *calibrates* thresholds
- `cn-agent-tool-protocol` — *supplies* raw call strings to gates

## References

- `references/providers/generic.md`
- `references/providers/jev.md`
- `references/providers/server.md`
- `references/providers/local.md`
- `references/deep-dive.md`
