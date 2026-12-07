# Concepts

[中文](../zh/concepts.md) · [EN index](./README.md)

Canonical rules live in repo `meta/` (Chinese as single source of truth). This page is the plain-language summary.

## Reasoning loop (every design session)

1. **Clarify** — assumptions, named out-of-scope, MVP (2–4), journeys with empty/error/deny  
2. **Quantify** — domain numbers that force architecture (table below)  
3. **Compose** — **invoke** building-block skills by name; do not invent from memory  
4. **Trade-offs** — Decision | Solves | Worsens | Change it when…  
5. **Stress** — failure × mitigate table (Weakest one-liner must not replace it)  
6. **Pivot** — if signal X → redraw only Y (separate from Stress)

| Pack | Quantify |
|------|----------|
| product | success metrics, hypothesis confidence, MVP journey count |
| frontend | LCP/INP/CLS, route JS, API p95 |
| mobile | cold start, binary size, offline, platform matrix |
| agent | latency, concurrency, token/cost, success rate |
| backend | QPS, storage, bandwidth, SLOs |
| delivery | deploy frequency, lead time, change fail rate, MTTR |
| ai-dev | human-gate count, retry cap, evidence level, blast-radius, irreversible list |
| skillware | surface count, script-gate coverage, config three layers, tiers in CI, host matrix |

## Orchestrator vs building blocks

- **`cn-*-design`**: orchestrator — method + answer contract.  
- **`cn-fe-*` / `cn-backend-*` …**: blocks — options/trade-offs for one concern.  
- Agents should **load blocks by name**, not paste the whole wiki into context.

## Design contract (short)

Missing Decision / Stress / Pivot (and for FE remote IO: Catalog + Interaction map) = **contract failure**.  
See `meta/REASONING-LOOP.md` and `meta/DESIGN-CONTRACT.md`.

## Settled conservation

For `docs/design/*` marked `status: settled`: **patch by default**; changing a Decision requires a fired Change-it-when plus a Decision delta.  
Settled stub (Clarify only): path **A restore prior** or **B draft/supersede** — never fake “no prior decisions → add”.

## Review & distill

| Protocol | Use |
|----------|-----|
| `cn-design-doc-review` | Audit design docs vs contract + silent flips vs prior |
| `cn-skill-distill` | Maintainer-only deepen of skill bodies (not day-to-day design) |

Packs may ship `meta/design-doc-review.overlay.md` for domain-specific gates.
