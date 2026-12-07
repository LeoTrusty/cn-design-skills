---
name: cn-product-example-mapping
description: >
  This skill should be used when a framed journey or MVP rule is still ambiguous
  and needs key examples, rules, and open questions before design handoff. Capture
  specification-by-example at product altitude. Do not use it as the place to ship
  the built-in Gherkin Feature file — hand stable cards to cn-product-gherkin.
  Do not write Cucumber step definitions, selectors, or UI scripts here.
---

# Example mapping

Turn one in-scope journey or rule into **rules + key examples + questions**.
Shared understanding is the output. Formal Feature syntax is **not** this skill's
job — after the map stabilizes, **must** invoke `cn-product-gherkin` so handoff
ships built-in declarative Features (As-a alone is not enough).

## When to / When NOT

**Use** when a locked journey still has contested outcomes (refund window, who
may check out, what “empty” means); before handoff if design would otherwise
invent the rule. **Don't** run it on every slogan in framing — only on rules
that can change MVP or acceptance. **Don't** open an IDE and type `Feature:`
in the discovery conversation. **Don't** write step definitions, selectors, or
CI jobs (those belong to `cn-delivery-ci-gates` / design packs).

## Clarify first

- Which **one** capability is on the table (not the whole product, not one button)?
- Can you write a so-that a user would care about? If not, it is an entry or a mechanism, not a story.
- Which outcome must an example be able to falsify?
- Who can answer a question — if nobody can, it is a question, not an example?

## What counts as one story

Apply before listing examples:

| Test | Split | Do not split |
|------|-------|----------------|
| So-that | Independent value (“see the order”, “pay”) | An entry, a confirm dialog, a charge step |
| Re-entry | Can start here without the previous step | Always continues in one sitting — one path, steps joined |
| Axis | Different capability | Account state, paid/unpaid, or a GTM cohort — those are **conditions** |

Smooth UX is not one story. Multiple doors into the same capability: write the capability once; doors are conditions. A capability you can open again later is its own story (the previous one hands off).

## Method

1. One story card: a capability already inside MVP (from
   `cn-product-journey-priority` / `cn-product-mvp-cut`).
2. **Rules** under it, in domain words. A rule the user can observe must become
   an example or an explicit question — not a prose aside.
3. **Key examples** under each rule that is not already obvious. One example is
   **one intent path**, not one click. Start another example only for a real
   fork, a different outcome (success vs fail), or interrupt/resume.
4. **Empty.** Name it on the journey table. Fold a pure empty into that path’s
   state row plus one line on when it is reachable. Give it its own example
   only when it is its own entry, a different exit, or its own recovery.
   Mutex rules need a negative: what must **not** appear.
5. **Failures, two layers.** Entitlement or “may I enter” failure is not the
   same as in-page data failure. A failure that blocks the job is its own
   outcome, not a toast footnote.
6. **Resume.** The return point is the last **committed** state, not “step 3
   of 7”. Uncommitted half-work is lost unless a rule says it is kept.
7. **Do not invent branches.** Exhaust states the product actually allows.
   A combination nobody has evidenced is a question — especially a skip path
   added only so the grid looks complete.
8. If the outcome is unknown, park a **question**. An example that needs a
   data concept nobody supplies is a **blocking** question, not a locked field.
   Questions go to `cn-product-handoff` — never into a scenario with a guessed Then.
9. Feedback from the map:
   - Many questions → not ready to pretend the rule is locked.
   - Many rules → slice the story; deferred rules become named OOS.
   - Many examples on one rule → split the rule (often validation vs happy use).
10. **Formulat is built-in and next.** When rules + examples are stable, invoke
    `cn-product-gherkin` and ship a full Feature block per in-scope story.
    Story cards and question cards do **not** go into the Feature. No selectors
    or routes in this skill either.

## Options

| Shape | Use when |
|-------|----------|
| Rules + rough examples + questions (default here) | Framing / discovery workshop |
| Map ready → hand to `cn-product-gherkin`（内置） | Rules stable; preparing handoff |
| No example | Rule is obvious to everyone — say so; still usually need a minimal Feature unless gherkin Options explicitly waive |

## What fails the example

- **Script, not spec:** “log in, click, type, see the welcome page.” If the
  wording must change when the UI changes, it is implementation.
- Incidental actors and data (“Tom”, a production id) that are not the rule.
- One scenario illustrating two rules (it fails when the other rule changes).
- Exhaustive boundary matrices, or a cartesian product of states the product never allowed.
- A story per account state or per entry point to the same capability.
- Imperative clicks, selectors, URLs, SQL, or “wait for” unless the product
  rule is genuinely about that mechanic.
- Stopping at As-a / I want / So that and skipping `cn-product-gherkin` on an
  in-scope contested story.

## Stress

- Formal Gherkin during discovery, so the room debates syntax instead of outcomes.
- Questions smuggled as scenarios with a guessed Then.
- Example map with no product decision-maker — three builders inventing policy.
- Treating a feature file as proof the hypothesis is true.
- Inventing a skip or a combo so the branch table looks exhaustive.
- Skipping formulat because “examples in prose are enough” when handoff needs
  built-in Features.

## Dos and don'ts

**Do:** One story at a time; domain words; defer surplus rules by name; then
call `cn-product-gherkin`.  
**Don't:** Own the Feature format here, or write Cucumber suites. Automation
stays in `cn-delivery-ci-gates`.

## Related

- `cn-product-journey-priority` — *picks* which slice is worth examples
- `cn-product-mvp-cut` — *receives* rules sliced out of a fat story
- `cn-product-gherkin` — *formulates* stable maps into built-in Features
- `cn-product-handoff` — *carries* Features and unanswered questions
- `cn-product-hypothesis-register` — *owns* whether the bet is true; examples only illustrate rules
- `cn-delivery-ci-gates` — *may* automate later; not specified here
