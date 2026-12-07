---
name: cn-product-roadmap-evolution
description: >
  This skill should be used when phasing product roadmap after MVP, or when
  portfolio constraints change what ships next. Plan evolution without stuffing MVP.
---

# Roadmap evolution

Phases after MVP: what **signal** promotes a refused item into scope.

## When to / When NOT

**Use** when OOS list is long; after a hypothesis dies or a metric threshold hits.
**Don't** hide phase-2 inside MVP wording. **Don't** dump features without triggers.

## Method

1. Start from MVP OOS triples (name · workaround · revisit when).
2. For each candidate phase, write a promotion row:

   | Item | Blocked on | Promotion trigger | Hypothesis / metric link |
   |------|------------|-------------------|--------------------------|
   | … | evidence / capacity / compliance date | observable event | H# / metric |

3. Valid triggers: metric thresholds; hypothesis falsified or confirmed; compliance
   date; capacity unlock; unprompted demand volume. Invalid: “when we're bigger”,
   calendar-only with no evidence.
4. Re-rank when primary hypothesis changes — do not silently inflate MVP.

## Change it when

- Metric thresholds hit; hypothesis falsified; compliance date; capacity unlock.
- Guardrail breach forces a trust/quality phase before growth items.

## Don't

- Hidden phase-2 inside MVP wording.
- Roadmap as feature dump without triggers.
- Promoting second persona before first persona's value hypothesis holds.

## Related

- `cn-product-mvp-cut` — *owns* current boundary
- `cn-product-hypothesis-register` — *supplies* kill/keep signals
- `cn-product-outcome-metrics` — *supplies* thresholds
