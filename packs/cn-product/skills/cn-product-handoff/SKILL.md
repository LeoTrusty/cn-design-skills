---
name: cn-product-handoff
description: >
  This skill should be used when handing product framing to cn-frontend-design,
  cn-backend-design, cn-mobile-design, cn-delivery-design, cn-agent-design, or
  cn-ai-dev-design (impl). Produce an explicit handoff contract so design /
  impl Clarify consumes facts.
---

# Handoff to design packs

Package framing so architecture packs **Clarify from facts**, not invent product.

## When to / When NOT

**Use** when MVP, OOS, metrics, and primary journeys are stable enough to unlock
design. **Don't** claim architecture settled. **Don't** embed BFF/API/QPS/CI YAML.

## Required handoff block

| Field | Content |
|-------|---------|
| Target pack(s) | e.g. `cn-frontend-design` (+ backend/mobile/delivery if needed) |
| Locked product decisions | Problem sentence; MVP (2–4); named OOS (+ triggers); primary journeys + empty/error/deny; outcome metrics |
| Open questions | See schema below — not a vague “TBD” pile |
| Non-goals for design | Explicit refusals. **Silence is not a non-goal** (agents fill gaps) |
| Hypothesis under test | Primary bet + falsifier + evidence rung (say vs behavior vs paid) |
| Key examples / Gherkin | In-scope stories ship **built-in** declarative Feature blocks via `cn-product-gherkin` (Background + path-level Scenarios). Prose-only As-a is not enough when rules were contested. Questions stay in Open questions. No selectors, step definitions, or Cucumber runners |
| Altitude | **What/why locked here.** How (routes, APIs, QPS, pipelines) stays in target packs. An implementation slice may describe only this period’s target behavior, but **this handoff still carries named OOS**. Do not delete refusals so the build doc “looks clean” |
| Optional `flow-id` hints | Stable ids for beachhead journeys so `cn-ai-dev` Map / impl-spec can bind AC without renaming product stories. Optional; if omitted ai-dev may propose ids when aligning |

## Method

1. Name target orchestrator(s) from client/constraint (Web → frontend; App →
   mobile; heavy distributed → backend; ship/CI → delivery; agent runtime → agent;
   coding/impl loop → `cn-ai-dev-design`).
2. Copy locked tables — do not paraphrase into vague “build a shop”.
3. List open questions. Each row: specific question · **one** owner ·
   blocking or non-blocking · which locked field it can change · interim
   assumption **only if product approved it** (else design must not invent).
   An undecided boundary stays an open question — do not mark it locked because
   nobody objected in review. An example that depends on a data concept nobody
   supplies is **blocking** until an owner exists — do not lock a made-up field.
4. Explicitly forbid silent product invention in design Clarify.

## Don't / anti-patterns

- Full BFF catalogs, route trees, QPS designs, pipeline YAML.
- “Architecture already decided” without Change-it triggers.
- Handoff that omits OOS — design (and agents) will reintroduce refused scope.
- Open question with no owner, or a blocking question smuggled in as “assume yes”.
- Click-scripts or Cucumber step/selector suites standing in for the product contract (declarative Feature blocks from `cn-product-gherkin` are required; automation is not).
- Handoff that only has As-a / I want / So that for contested in-scope rules and skips built-in Features.
- Stripping OOS from the only product document because an implementation spec “must not mention later”.
- Weakest point that only discusses tech stack, never hypothesis/cut risk.

## Related

- All `cn-*-design` orchestrators — *consume* this contract in Clarify
- `cn-ai-dev-impl-spec` — binds handoff + optional `flow-id` into AC (does not rewrite JTBD)
- `cn-product-mvp-cut` · `cn-product-outcome-metrics` · `cn-product-journey-priority`
- `cn-product-example-mapping` · `cn-product-gherkin` — examples then built-in Features
