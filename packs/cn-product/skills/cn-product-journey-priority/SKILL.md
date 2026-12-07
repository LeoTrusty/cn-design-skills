---
name: cn-product-journey-priority
description: >
  This skill should be used when prioritizing user journeys for an MVP, including
  empty/error/deny awareness. Rank journeys before architecture packs design screens.
---

# Journey priority

Order **2–4** core journeys. Prefer a table — happy path alone is a miss.

## When to / When NOT

**Use** after problem + primary hypothesis; before MVP capability freeze.
**Don't** emit screen laundry lists without jobs. **Don't** defer all failure
paths to “design will handle it”.

## Clarify first

- Which journey delivers the first value outcome (activation)?
- Which failures destroy trust or money if ignored?
- Which journeys are roadmap-only (second persona/scenario)?

## Method

1. List candidate journeys **verb-first** (browse → buy → track).
2. Rank by: serves primary hypothesis · frequency · irreversibility/trust.
3. Keep **2–4** in MVP; park the rest on roadmap with promotion triggers.
4. **Walking skeleton.** If the outcome needs a chain (browse → pay → see order),
   that chain is backbone: do not rank “pay” below “browse” and ship a hole.
   Cut **depth** under each step (guest checkout, manual refund) — the ribs —
   not the vertebrae. A second journey off the chain (reviews, recommendations)
   can stay out.
5. For each MVP journey, fill a state table (N/A allowed, blanks forbidden):

   | Journey | Why now | Empty | Error | Deny |
   |---------|---------|-------|-------|------|
   | … | … | first-use / no data | … | authz / policy |

6. **Distinguish:** first-use empty ≠ filtered-empty ≠ error ≠ deny. Activation
   journey's **first-use empty** is P0-class product concern — still in MVP
   framing even when UI is thin. The table means the state is **in scope**, not
   that each cell is its own story. `cn-product-example-mapping` decides when an
   empty is only a state row.
7. **Two failure layers** on the error cell when both exist: cannot tell if the
   actor may enter, versus the page data failed. Do not collapse them.
8. Hand contested rules to `cn-product-example-mapping`. Hand screen/FSM work to
   `cn-*-requirements-scoping` / design packs;
   product owns which journeys and which states are in-scope.

## Pitfalls

- Happy-path-only ranking.
- One “and also handle errors” footnote instead of a table.
- Secondary journeys silently promoted into MVP.
- Prioritizing backbone steps against each other and dropping the one that completes the outcome.
- Splitting journeys by paid/unpaid or by entry point instead of by capability.
- Calling a smooth chain one journey when a later step can be re-entered alone.

## Dos and don'ts

**Do:** Verb-first; explicit N/A; keep secondary on roadmap.  
**Don't:** Prescribe route trees or component maps here.

## Related

- `cn-product-example-mapping` — *illustrates* contested rules on the chosen slice
- `cn-product-mvp-cut` — *cuts* capabilities from ranked journeys
- `cn-product-outcome-metrics` — *ties* journeys to outcomes
- Downstream `cn-*-requirements-scoping` — *expands* screens/states
