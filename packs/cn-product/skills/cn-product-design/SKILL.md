---
name: cn-product-design
description: >
  This skill should be used when the user asks to frame a product, define MVP
  scope, register product hypotheses, set outcome metrics, prioritize journeys,
  or hand off into architecture design. Drive thin product discovery / framing
  by composing cn-product-* blocks — not UI, backend, or CI architecture. Use
  whenever this concern is active, even if they do not name `cn-product-design`.
---

# Product framing (orchestrator)

Drive **thin product discovery / framing** by composing `cn-product-*` blocks.
Output is a **handoff** for `cn-*-design`, not an architecture doc.

## First action

Load this skill fully, then drive `../../../../meta/REASONING-LOOP.md` and
`../../../../meta/DESIGN-CONTRACT.md`. Invoke building blocks by name; do not
paraphrase from memory. Prefer **两遍 Compose**; never silently flip settled
decisions. **残壳 settled** → A restore / B greenfield.

## Routing

1. `cn-product-problem-framing`
2. `cn-product-hypothesis-register`
3. `cn-product-outcome-metrics`
4. `cn-product-journey-priority` + `cn-product-mvp-cut`
5. `cn-product-handoff` when ready for architecture packs
6. `cn-product-roadmap-evolution` when portfolio / phasing is in scope
7. `cn-product-framing-diagram` when the framing settles

## Guardrails

- One-sentence problem before features.
- MVP = 2–4 capabilities + **named** out-of-scope (≥3 or explicit YAGNI).
- Metrics are outcomes with units/windows — not «更好用».
- Hypotheses must say how they die (falsify).
- **Do not** emit route trees, BFF catalogs, QPS designs, or pipeline YAML here.
- Handoff names target pack(s) and which product decisions are locked.
- Prefer cheapest framing that unblocks design — except Settled 守恒.

## Answer contract

Family Required chapters apply. Product-specific minimum:

1. Clarify — problem sentence + assumptions + named out-of-scope + MVP (2–4) +
   journeys with empty/error/deny (or N/A) table.
2. Quantify — outcome metrics table (+ hypothesis confidence/risk if used).
3. Compose — skill-tagged framing blocks; **handoff** section when exiting to design.
4. Decision table · Stress · Pivot · Weakest · Skills composed · Heading provenance.
5. Settled patch → Decision delta.

### Heading provenance

| Heading | Tag |
|---------|-----|
| Clarify / 问题陈述 | `cn-product-problem-framing` |
| 假设登记 | `cn-product-hypothesis-register` |
| Quantify — 成功指标 | `cn-product-outcome-metrics` |
| 旅程优先级 | `cn-product-journey-priority` |
| MVP 切刀 | `cn-product-mvp-cut` |
| Handoff | `cn-product-handoff` |
| Stress / Pivot / Trade-offs / Weakest / delta | `cn-product-design` |

## Building-blocks index

| When… | Use |
|-------|-----|
| Whose pain / JTBD | `cn-product-problem-framing` |
| Bets & falsifiers | `cn-product-hypothesis-register` |
| Success metrics | `cn-product-outcome-metrics` |
| Journey order | `cn-product-journey-priority` |
| MVP / refuse list | `cn-product-mvp-cut` |
| Pass to cn-*-design | `cn-product-handoff` |
| Later phases | `cn-product-roadmap-evolution` |
| Diagram | `cn-product-framing-diagram` |
