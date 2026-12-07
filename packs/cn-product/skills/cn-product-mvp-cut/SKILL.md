---
name: cn-product-mvp-cut
description: >
  This skill should be used when cutting MVP scope and writing named out-of-scope
  for product framing. Force 2–4 capabilities that can falsify the riskiest
  hypothesis, plus explicit refusals with revisit triggers.
---

# MVP cut

**2–4 capabilities** + **named out-of-scope**. “Minimal” means *minimum that can
falsify the active riskiest hypothesis* — not fewest screens.

## When to / When NOT

**Use** after a one-sentence problem and at least one load-bearing hypothesis;
when scope creeps mid-framing. **Don't** use MoSCoW/RICE scores as the default
cutter (scoring theater). **Don't** cut trust/floor items as “YAGNI”.

## Clarify first

- Which single hypothesis does this MVP mainly test?
- Can the first ~10 customers finish the core job without each candidate?
- What is the manual workaround if we refuse an item?

## Method

1. **OOS co-equal (prefer first).** For every refused item write a triple:
   | Feature (named) | Manual workaround now | Revisit when (observable) |
   |-----------------|----------------------|---------------------------|
   Vague “account stuff” / “later maybe” / Later-with-no-trigger = **invalid**.
   **Silence is not exclusion** — unnamed cuts get rebuilt (especially by agents).
2. **Who we do not serve** (same triple shape): excluded segment · why now ·
   observable disqualifier + revisit trigger. “Not our ICP” without a checkable
   fact does not count.
3. **Map journeys → minimum capabilities** that keep the primary hypothesis
   observable. Prefer verb sequences over page laundry lists.
4. **Cut ladder** (apply in order):
   - Manual ops before automate
   - Buy/reuse before build
   - Freeze settings to defaults before preference surfaces
   - Defer second persona / second scenario
5. **Floor — do not cut as product YAGNI** (deepen tech in owning packs; here
   only require them as product constraints):
   - Data not silently lost
   - Secrets not in client
   - Authoritative money/amount checks (server-side when payments exist)
   - Actionable error/deny copy (user knows what to do next)
   - Minimum instrumentation so verification is visible (who did what)
6. **Appetite (optional constraint, not a universal sprint length).** A chosen
   time budget forces scope to fit. It is not an estimate of a fixed design, and
   not “always two weeks / six weeks”. If the chain cannot fit, narrow the
   problem — do not copy a vendor’s batch size as the family default.
7. **No impact, no capability.** A deliverable that does not change an actor’s
   observable behavior is OOS, even if a stakeholder likes it.
8. **Controversial cuts** → Decision row: solves / worsens / change-when.
   Name rabbit holes (known traps) separately from no-gos.
9. **Swap rule (optional, mid-build):** new idea enters OOS unless an equal-or-
   larger not-started item is removed.
10. Fat rules with many examples → `cn-product-example-mapping` slices them;
    the deferred slice comes back here as named OOS.

Target **≥3 named OOS** (or explicit YAGNI + refused alternatives).

## Stress

- OOS sneaking back via “small adds” with no swap / no trigger.
- MVP so thin it cannot falsify the main hypothesis.
- Four hypotheses tested at once → failure unexplained.
- Cutting instrumentation “to go faster” → two weeks of vibes.
- Off-segment requests accepted because the exclusion never costs a decline.

## Dos and don'ts

**Do:** Name refusals; attach triggers; one primary hypothesis per slice.  
**Don't:** Hide phase-2 inside MVP wording; encode BFF/routes/QPS as product musts.

## Related

- `cn-product-hypothesis-register` — *supplies* which bet MVP must kill/keep
- `cn-product-journey-priority` — *feeds* capability cut
- `cn-product-handoff` — *locks* MVP + OOS for design packs
- `cn-product-roadmap-evolution` — *promotes* OOS when triggers fire
