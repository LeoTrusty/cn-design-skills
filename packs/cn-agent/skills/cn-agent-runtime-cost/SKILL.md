---
name: cn-agent-runtime-cost
description: >
  This skill should be used when the user asks about agent cost, latency, token
  budgets, model routing, prompt caching, rate limits, or runtime economics of
  agents. Design cost and performance budgets for agent runs. Use it whenever
  this concern is active, even if they do not name `cn-agent-runtime-cost`.
---

# Runtime & cost

Agents multiply model calls with tools. Design **budgets** (tokens, $, wall
time) and **routing** (which model / cache / parallelism) so quality fits an
envelope you can afford at scale.

## When to reach for this

- $/task too high; latency SLOs missed.
- Choosing models for planner vs worker vs judge.
- Prompt caching, batching, or truncation strategy.
- Capacity / rate-limit planning.

## When NOT to

- Defining memory tiers — `cn-agent-memory-context` (feeds this).
- Auth spend caps as safety policy — pair with `cn-agent-permissions-sandbox`.
- Eval suite design — `cn-agent-observability-evals` (measures this).

## Clarify first

- **Unit economics?** Target $/successful task and p95 latency.
- **Traffic shape?** Spiky vs steady; interactive vs batch.
- **Where tokens go?** System, tools schemas, history, retrieved, generation.
- **Cacheable prefixes?** Stable tools/system?
- **Degrade modes?** Smaller model, fewer tools, ask user earlier.

## The options

| Option | Use when |
|--------|----------|
| **Hard run budgets** (default) | Production agents |
| **Model routing** | Easy vs hard steps; draft vs finalize |
| **Prompt caching / stable prefixes** | Repeated system+tools |
| **Result truncation / paging** | Fat tool outputs |
| **Batch / async** | Non-interactive workloads |
| **Speculative smaller model** | Classification / routing only |
| **Typed judgment router** | Finite model/queue pick with review band (`cn-agent-typed-judgment`) |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Always largest model | Peak quality | Margin death | Route easy steps down |
| Aggressive cache | Cost/latency | Stale prefix bugs if churn | Keep tools/system stable |
| Tiny context | Cheap | Quality drop | Retrieve smarter, don't starve policy |
| Unbounded tools in parallel | Speed | Rate limits + $ spikes | Cap concurrency |
| No degrade mode | Simple | Outages feel like hard down | Define fallbacks |

## Behavior under stress

- **Retry storms:** errors amplify $. *Mitigate:* shared retry budget with
  orchestration; exponential backoff; idempotent tools.
- **Context bloat:** history + tools eat the window. *Mitigate:* compaction;
  schema minify; truncate receipts.
- **Cache misses:** prefix changes every turn. *Mitigate:* stable ordering;
  put volatile content last.
- **Rate limits:** 429 cascades. *Mitigate:* queue, jitter, model fallback.
- **Hidden judge/eval cost:** offline spend surprises. *Mitigate:* separate
  budgets; sample.

**Monitor:** $/success, tokens by segment, cache hit rate, p95 latency,
429 rate, retries/run, model mix.

## How to apply

1. Measure token breakdown on real traces.
2. Set hard caps per run; enforce in host (not only prompt).
3. Stabilize cacheable prefixes; minify tool schemas.
4. Route: small model for triage; larger for hard synthesis.
5. Truncate tool results; page on demand.
6. Provider notes → `references/providers/<server|local>.md`.
7. Decision table in the answer.

## Dos and don'ts

**Do**
- Optimize for $/successful outcome, not $/token vanity.
- Enforce budgets in the orchestrator.
- Keep system+tool schemas stable for caching.
- Plan degrade paths (model downshift, ask user).

**Don't**
- Don't ignore tool result tokens — often the majority.
- Don't call the largest model for every classifier hop.
- Don't retry without a shared budget.
- Don't "fix" cost by deleting safety context.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| $/successful task | Primary KPI |
| Tokens: tools vs history vs gen | Where to cut |
| Cache hit % | Prefix strategy |
| p95 latency | Routing / parallel |
| 429 / retry rate | Capacity design |

## Choosing a provider

Default generic. API vendors differ on caching/billing — see providers.

## Related building blocks

- `cn-agent-orchestration` — *enforces* step/time/$ caps
- `cn-agent-memory-context` — *drives* context size
- `cn-agent-tool-protocol` — *schemas & results* as token sinks
- `cn-agent-observability-evals` — *reports* cost/quality
- `cn-agent-typed-judgment` — *cheap* route/gate vs large-model spend

## References

- `references/providers/generic.md`
- `references/providers/server.md`
- `references/providers/local.md`
- `references/deep-dive.md`
