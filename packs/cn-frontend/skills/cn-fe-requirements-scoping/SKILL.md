---
name: cn-fe-requirements-scoping
description: >
  This skill should be used when the user asks about frontend requirements, UI
  scope, out of scope, MVP screens, or clarifying a vague "design this React app"
  prompt. Turn a vague UI prompt into functional scope, UX constraints, and
  explicit out-of-scope. Use it whenever this concern is active, even if they do
  not name `cn-fe-requirements-scoping`.
---

# Requirements scoping (frontend)

Turn a vague UI ask into three lists: **what the product does on screen**,
**numbers/qualities that shape architecture**, and **explicit out-of-scope**.
Skipping this is how designs solve the wrong app.

## When to reach for this

Step 1 of open-ended frontend design; broad prompts ("design a dashboard");
mid-design when a new constraint appears. Reflex to open Redux/Next before stating
the user journey is the trigger.

## When NOT to

Don't interrogate forever — enough clarity for a first hypothesis. Don't accept
every nice-to-have (YAGNI). Don't re-scope on every clarifying nudge.

## Clarify first

- **Who / which clients?** Consumer vs internal; desktop/mobile web; locales.
- **Core journeys (2–4)?** Verb-first: search → open → edit → share.
- **Screens for MVP?** Name them; defer the rest.
- **Data & freshness?** What must be live vs cached vs local-only.
- **Authz?** Roles; what a denied user sees.
- **Budgets?** First paint / interaction targets (hand to `cn-fe-ux-budget`).

If unanswered, **write assumptions aloud** and proceed.

## Method steps

1. **Restate in one sentence** — product + primary actor + core outcome.
2. **Functional list** — user-visible capabilities (no "use Redis/Zustand").
3. **Rank & cut** — 2–4 MVP capabilities; defer the rest explicitly.
4. **Screen map** — MVP screens + key empty/error/deny paths.
5. **Non-functionals** — budgets, devices, offline?, i18n, a11y bar; numbers over adjectives.
6. **Out-of-scope list** — named exclusions (admin, native app, realtime… ).
7. **Confirm the three lists** — contract for the rest of the loop.

Hand budgets to `cn-fe-ux-budget`; then compose building blocks.

## Pitfalls / where it misleads

- **Solution-shaped requirements** ("we need microfrontends") — rewrite as need.
- **Unquantified NFRs** ("fast", "scalable") — force a number or assumption.
- **Screen sprawl** — twenty screens for an MVP.
- **Silent auth/empty paths** — happy path only designs fail review.
- **Stack religion** — picking Next/Redux before journeys exist.

## Dos and don'ts

**Do:** Write assumptions; keep lists short; name out-of-scope.  
**Don't:** Produce a finished component tree from scoping alone.

## Related building blocks

- `cn-fe-ux-budget` — *quantifies* interaction/load targets next
- `cn-frontend-design` — *orchestrates* after scope is written
- `cn-fe-error-ux` — *consumes* empty/deny paths named here

## References

- Family loop: `meta/REASONING-LOOP.md`
- Sibling spirit: system-design `requirements-scoping` (different domain numbers)
