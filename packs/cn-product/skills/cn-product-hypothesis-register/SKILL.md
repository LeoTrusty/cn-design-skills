---
name: cn-product-hypothesis-register
description: >
  This skill should be used when registering product assumptions, bets, and
  falsifiers for discovery or MVP framing. Keep a living hypothesis register
  ordered by riskiest-assumption-first.
---

# Hypothesis register

List **bets that can die**. Each row must say how it dies *before* you look at
results.

## When to / When NOT

**Use** after problem framing; when MVP scope arguments are really about beliefs.
**Don't** dump untestable strategy prose. **Don't** ship features that only make
sense if a dead hypothesis were true.

## Clarify first

- What must be true for this MVP to be worth building?
- Value hypothesis still open, or only growth/channel left?
- Cheapest experiment that could *disprove* the top risk?

## Options

| Shape | Use when |
|-------|----------|
| Riskiest assumption first (RAT) | Unknown market/behavior; default for new framing |
| Thin register (3–7 rows) | MVP framing session |
| Experiment backlog | Active discovery with multiple tests queued |

Match the **cheapest** test to the unknown. Do not skip ahead to a build.

| Unknown | Test | Fail if you… |
|---------|------|----------------|
| Would anyone even try? | Fake door / waitlist, honest “not built yet” | Treat a click as payment or as product-market fit |
| What steps does the job actually take? | Concierge — a person does it in the open | Hide the human and pretend you tested the UI |
| Will they use *this* designed experience? | Wizard of Oz — front looks real, work is manual | Charge for automation that does not exist, or let staff read data the user thinks only a machine sees |
| Did the shipped slice move the outcome? | Real slice vs the pre-registered threshold | Move the threshold after the result |

## Method

1. Surface assumptions; rewrite each as a **hypothesis**:
   class · claim · why it matters · evidence now · how to falsify · owner.
   **Class** (tag, don't skip desirability): desirability | viability |
   feasibility | usability | harm. Feasibility/usability *detail* is handed to
   design packs — product only keeps the bet that would kill the slice.
   Loud opinion (including the founder's) = **no evidence**.
2. Prefer four-part claim when possible:
   `[segment] in [situation] will [observable behavior] → [measurable result]`.
3. Rank by **impact-if-wrong × lack of evidence / cost-to-validate**. Test the
   important-and-unevidenced cell first. Top row is the one this MVP slice
   mainly tests — **one primary** per slice.
   Evidence strength (do not promote on weak rungs alone):
   say (“I'd use it”) < story of past behavior < observed behavior <
   money or a signature.
4. **Value before growth** when both are untested (need/use before acquisition
   viral loops).
5. **Pre-register** pass / fail / inconclusive thresholds and the decision
   (proceed / pivot / stop) before running the test.
6. Map retained MVP capabilities to the primary hypothesis; capabilities with
   no hypothesis → OOS or new row.

## Stress

- Untestable “strategy” sentences.
- Post-hoc threshold shopping after results arrive.
- Testing four hypothesis classes at once → cannot attribute failure.
- Confirmation-only tests (can only cheer, never kill the bet).
- Treating interview enthusiasm as proof the bet is true.

## Dos and don'ts

**Do:** Positive falsifiable form; cheap tests first; thin tables.  
**Don't:** Equate “users will like it” with a hypothesis.

## Related

- `cn-product-mvp-cut` — *scopes* the minimum that can kill/keep the top bet
- `cn-product-outcome-metrics` — *supplies* measurable falsifiers
- `cn-product-roadmap-evolution` — *reacts* when bets die or promote
