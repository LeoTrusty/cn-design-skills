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
5. `cn-product-example-mapping` when an in-scope rule is still ambiguous
6. `cn-product-gherkin` — **built-in** before handoff: formulat stable stories into declarative Feature blocks (As-a alone is not enough)
7. `cn-product-handoff` when ready for architecture packs
8. `cn-product-roadmap-evolution` when portfolio / phasing is in scope
9. `cn-product-framing-diagram` when the framing settles

## Guardrails

- One-sentence **solution-free** problem before features (beachhead + situation +
  progress/outcome). One target **opportunity** before a solution list. Name who
  is **not** served with an observable disqualifier.
- MVP = 2–4 capabilities that can falsify the **riskiest** hypothesis + **named**
  OOS (≥3 or explicit YAGNI); each OOS row = name + workaround + revisit trigger.
  **Silence is not exclusion.**
- Metrics: outcome / leading inputs / guardrails with units/windows — not «更好用»
  or vanity totals; speculative cells **初值待测**.
- Hypotheses: class + how they die + pre-registered thresholds; evidence rung
  (say < behavior < paid); desirability before growth; one primary bet per slice.
- Journeys: verb-first 2–4 with empty|error|deny (or N/A) — not happy-path-only.
  If the outcome needs a chain, keep a thin path through that backbone; cut
  depth, not a hole in the path.
- Contested rules: one capability per story; key examples are intent paths, not
  clicks (`cn-product-example-mapping`). Do not invent branches to fill a grid.
  After the map stabilizes, **built-in** `cn-product-gherkin` Feature blocks are
  required for in-scope stories — not optional prose. Do not write UI scripts,
  step definitions, or selectors here.
- Rates name numerator and denominator. Baselines without a source stay
  **初值待测**. Implementation specs may omit later work; this framing still
  lists named OOS.
- **Do not** emit route trees, BFF catalogs, QPS designs, or pipeline YAML here.
- Handoff stays at what/why: target pack(s), locked decisions, owned open
  questions (blocking vs not), explicit non-goals. Reviewed ≠ locked.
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
| 关键例子 | `cn-product-example-mapping` |
| 行为规格（Gherkin） | `cn-product-gherkin` |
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
| Rules / key examples | `cn-product-example-mapping` |
| Built-in Feature formulat | `cn-product-gherkin` |
| Pass to cn-*-design | `cn-product-handoff` |
| Later phases | `cn-product-roadmap-evolution` |
| Diagram | `cn-product-framing-diagram` |
