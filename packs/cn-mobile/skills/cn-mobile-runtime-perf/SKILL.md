---
name: cn-mobile-runtime-perf
description: >
  This skill should be used when the user asks about mobile performance, cold start, jank, FlatList, Flutter rebuilds, package size. Cold start, frames, bridge/rebuild costs; mirrors cn-fe-rendering-perf principles. Use it whenever this concern is active, even if they do not name `cn-mobile-runtime-perf`.
---

# Mobile runtime performance

Cold start, frames, bridge/rebuild costs; mirrors cn-fe-rendering-perf principles.


**Ownership:** deep theory *mirrors* `cn-fe-rendering-perf` — keep platform-specific deltas here; link, do not copy long prose.

## When to reach for this

When the design turns to this concern (see description triggers).

## When NOT to

When no number/constraint shows this part is needed (YAGNI), or another block already owns the decision.

## Clarify first

- What user-visible failure happens if we get this wrong?
- What budget / scale / platform constraints apply?
- What is the cheapest option that still works?

## The options

| Option | Use when |
|--------|----------|
| _(scaffold)_ Option A | Default / simple path |
| _(scaffold)_ Option B | When constraints exceed A |

_Replace scaffold rows during authorship._

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| A | TBD | TBD | TBD |
| B | TBD | TBD | TBD |

## Behavior under stress

- How this part fails under load, partial outage, or bad input.
- How it can *amplify* an outage (retry storms, render thrash, tool loops).
- What to monitor.

## How to apply

1. Answer Clarify first.
2. Pick from options using the trade-off table.
3. Set key knobs / budgets.
4. Stress-test the choice.
5. If a platform is named, read `references/providers/<platform>.md`.
6. Show a Decision | Solves | Worsens | Change it when… table in the answer.

## Dos and don'ts

**Do:** Justify with solves/worsens/when-to-change; keep generic forces in the body.  
**Don't:** Name a library without trade-offs; dump encyclopedia filler.

## Numbers that matter

List the quantities that change the pick (latency budget, list length, payload size, cold-start ms, token cost, …).

## Choosing a provider

Default to the generic recipe above. If the user names a platform, read `references/providers/<platform>.md`. If no file exists, the generic recipe is the answer — do not invent APIs.

## Related building blocks

- `cn-mobile-app-lifecycle` — *pairs with*
- `cn-mobile-navigation` — *pairs with*

## References

- `references/providers/generic.md` — vendor/platform-neutral mapping notes
- `references/providers/rn.md` — rn mapping
- `references/providers/flutter.md` — flutter mapping
- `references/providers/kmp.md` — kmp mapping

