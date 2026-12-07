---
name: cn-product-outcome-metrics
description: >
  This skill should be used when defining product success / outcome metrics,
  time windows, leading inputs, and guardrails for MVP framing. Quantify
  product goals that force scope cuts — not vanity totals.
---

# Outcome metrics

Numbers that **force MVP cuts**. Vanity without decision value does not qualify.

## When to / When NOT

**Use** once the problem sentence exists; to choose which journey is #1; before
handoff so design packs inherit budgets of *product* success. **Don't** mandate
a numeric North Star like DAU for every product. **Don't** treat AARRR as a
mandatory default recipe — it is a **diagnostic map** (optional).

## Clarify first

- What entity receives value (user / account / order…)?
- What behavior means value was *received* (not company activity)?
- Window (day/week) frequent enough to steer the MVP?
- What must not get worse while we chase the outcome (guardrails)?

## Starter table

| Layer | Question | Example shape | Forces |
|-------|----------|---------------|--------|
| Outcome | Value received? | Weekly buyers completing first paid order | Journey #1 must reach paid success |
| Leading input | Controllable precursor? | Time-to-first-add-to-cart; activation rate | Shorten path; drop side journeys |
| Guardrail | What must not worsen? | Cancel/refund rate; support contacts; stock-out surprises | Error/deny paths stay in MVP |
| Lagging (optional) | Durable confirmation? | D7 repeat purchase | Post-purchase in MVP? or roadmap trigger |

Write the primary outcome as a **sentence** (entity + event + window), then fill
definitions. No source for a baseline → **初值待测** or **N/A + why**, never an
invented number.

A rate needs both a numerator event and a denominator event. If one event is
the denominator for two populations, name the dimension that splits them
(for example empty versus populated). Otherwise an empty state silently
changes the rate.

### Vanity gate

If a metric **only ever rises** (lifetime signups, cumulative page views) and
never tells you to cut scope, reject it as a success metric for framing.

## Outcome altitude

Discovery framing wants a **product outcome**: a customer behavior (or a
tightly defined sentiment) inside a window. Two neighbors are usually wrong
as the *primary* framing metric:

| Type | Example | Use |
|------|---------|-----|
| Business outcome | revenue, share, churn $ | Lagging context / viability bet — not the only steering number |
| Product outcome | weekly buyers who complete a paid order | **Default primary** for framing |
| Traction / feature | clicks on one button | Too narrow to choose opportunities; optional input |

## Method

1. Pick one primary **product** outcome tied to the riskiest desirability bet.
2. Add 1–3 leading inputs the team can move in the MVP window.
3. Add ≥1 guardrail (trust / quality / harm).
4. Tie each metric to a journey or capability; orphans → cut metric or cut scope.
5. Hand instrumentation intent to design packs via handoff — do not design
   pipelines/QPS here.

## Pitfalls

- “更好用 / 提升体验” with no unit or window.
- North Star = company activity (emails sent, deploys).
- Correlating with revenue in-period without entity definition (whale distortion).
- Skipping guardrails → optimizing activation while trust collapses.
- Using only revenue, or only one-button traction, as the framing North Star.
- A completion rate whose denominator is only a click, or that mixes empty views into the same event with no split.

## Related

- `cn-product-journey-priority` — *orders* paths the metrics imply
- `cn-product-mvp-cut` — *cuts* what metrics do not need
- Downstream observability — *implements* events; product owns definitions
