# Concepts

[中文](../zh/concepts.md) · [EN index](./README.md)

Authority lives in `meta/` (Chinese SoT). Cross-pack chaining → [composition](./composition.md).

## Reasoning loop

Clarify → Quantify → Compose (invoke named blocks; cross-pack via handoff) → Trade-offs → Stress → Pivot (separate from Stress).

| Pack | Quantify |
|------|----------|
| product | metrics, hypothesis confidence, MVP journeys |
| frontend | LCP/INP/CLS, route JS, API p95 |
| mobile | cold start, binary size, offline, platforms |
| agent | latency, concurrency, token/cost, success |
| backend | QPS, storage, bandwidth, SLO |
| delivery | deploy freq, lead time, fail rate, MTTR |
| skillware | surfaces, script-gate coverage, config split, Tier→CI, hosts |
| ai-dev | human gates, retries, evidence, blast-radius (no modules page) |

## Orchestrator vs blocks vs packs

`cn-*-design` orchestrates; `cn-fe-*` / `cn-backend-*` … are in-pack blocks; across packs use product handoff then domain orchestrators ([composition](./composition.md)).

## Contract & settled

Missing Decision / Stress / Pivot (and FE Catalog+Interaction for remote IO) = contract fail. Settled `docs/design/*` default to patch + Decision delta.

Review / distill / evals: `cn-design-doc-review` · `cn-skill-distill` · `cn-skill-evals`.
