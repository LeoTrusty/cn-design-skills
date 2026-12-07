---
name: cn-product-problem-framing
description: >
  This skill should be used when framing the product problem, user job, pain,
  and desired outcome before architecture. Turn vague product asks into a
  solution-free one-sentence problem. Use whenever this concern is active.
---

# Problem framing

Write **who + situation + desired progress/outcome** in one sentence. Features
come later. A sentence that already names a screen, stack, or “AI app” fails.

## When to / When NOT

**Use** at the start of open-ended framing; when asks are solution-shaped; when
actors or jobs are fuzzy. **Don't** interrogate forever — enough clarity for a
first hypothesis and MVP cut. **Don't** invent architecture to “clarify” product.

## Clarify first

- **Beachhead** — one narrow actor + trigger (not a market slogan like “everyone”)?
- Context of use (which day does this apply)?
- What fails today (old way / workaround)?
- Adjacent jobs **and** who we do **not** serve (observable disqualifier) — OOS seeds?
- Consequence if unsolved (observable, not “frustrating”)?

If unanswered, **write assumptions aloud** and proceed.

## Method

1. Draft one sentence. Prefer either:
   - `When [situation], I want to [progress], so I can [outcome].` or
   - `[Actor] struggles to [goal] when [situation], leading to [consequence].`
2. Run three tests; rewrite until they pass:
   - **Situation** — can you tell which day/trigger this applies?
   - **Rival** — could a competitor or doing nothing do the job? If only *our*
     feature fits, you described a solution.
   - **Evidence** — interview/ticket/behavior cite, or mark **假设** explicitly.
3. **Opportunity test.** State the need in the problem space. If only one
   product/feature could satisfy it, you wrote a solution — rewrite until a
   rival or workaround still fits. Pick **one target opportunity** before
   listing solutions. Do not require a full opportunity-solution tree every time.
4. **Beachhead + anti-persona.** One segment sentence. Name who is out with an
   **observable** disqualifier (“fewer than two stores”, not “not urgent”).
   An exclusion that would never make you decline a real ask is not a decision.
5. **Four forces are lenses, not a score.** On a real switch story, note push
   (status quo broke), pull (imagined progress), anxiety (fear of the new),
   habit (why the old way stays). Do not weight them. One interview is not
   prevalence. If anxiety or habit is what blocks the switch, that is the bet —
   do not answer it with a longer feature list. Hand bets to
   `cn-product-hypothesis-register`.
6. Name constraints (compliance, market, platform) as assumptions — hand to
   `cn-product-hypothesis-register`.
7. Adjacent jobs / non-goals / excluded segments → `cn-product-mvp-cut` OOS.
8. Hand metrics to `cn-product-outcome-metrics`; journeys to priority + MVP cut.
   A deliverable that changes no actor's behavior is not a framed need.

## Pitfalls

- Solution-shaped problems (“we need an app with AI / BFF / microservice”).
- Persona slogans with no situation (“as a marketer I want better reports”).
- Multiple actors collapsed into one vague “user” / “everyone”.
- Emotional fluff consequences with no observable cost.
- Jumping from outcome to a feature list with no target opportunity.
- Anti-persona that is a vibe (“not enterprise enough”) and never declines anyone.

## Dos and don'ts

**Do:** Kill slogans; separate actors; seed OOS early.  
**Don't:** Prescribe UI/routes/APIs in the problem sentence.

## Related

- `cn-product-hypothesis-register` — *registers* load-bearing bets next
- `cn-product-mvp-cut` — *consumes* adjacent jobs as named refusals
- `cn-product-design` — *orchestrates* framing loop
