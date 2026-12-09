# Concepts

[中文](../zh/concepts.md) · [EN index](./README.md)

Authority lives in `meta/` (Chinese SoT). Cross-pack chaining → [composition](./composition.md).  
**One name, one meaning (layout / maintenance)** → [`docs/protocol/glossary.md`](../../protocol/glossary.md) (definition home; this page is a skim).

## Vocabulary skim (repo layout)

| Term | In plain English | Anchor |
|------|------------------|--------|
| **pack** | Installable domain plugin (`packs/cn-*`) | [pack](../../protocol/glossary.md#pack) |
| **steward** | Family governance surface — **not** a domain pack | [steward](../../protocol/glossary.md#steward) |
| **meta** | Family contracts + distill / evals machinery | [meta](../../protocol/glossary.md#meta) |
| **block (积木)** | One skill inside a pack | [block](../../protocol/glossary.md#block) |
| **shell (壳)** | Skill product shell (skillware), not docs protocol | [shell](../../protocol/glossary.md#shell) |
| **distill** | ACCEPT lands in `references/`; process drafts stay out | [distill](../../protocol/glossary.md#distill) |
| **intro** | Human-facing intro — **not** ownership SoT | [intro](../../protocol/glossary.md#intro) |

Do not confuse: `cn-skill-distill` / `cn-skill-evals` (meta) ≠ `cn-skillware` / `cn-sw-*` (shell). Product steward is **not built**.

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
