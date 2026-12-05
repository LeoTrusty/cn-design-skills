---
name: cn-fe-ux-budget
description: >
  This skill should be used when the user asks about TTI budget, performance
  budget, interaction budget, Core Web Vitals targets, LCP, INP, CLS, or how fast
  the UI must feel. Set interaction and performance budgets that force
  architecture choices. Use it whenever this concern is active, even if they do
  not name `cn-fe-ux-budget`.
---

# UX & performance budgets

Write **numbers that force architecture**: load, interaction, stability, and
payload. Without budgets, "optimize" is taste. With budgets, code-split,
prefetch, and virtualization become justified moves.

## When to reach for this

After scoping, before deep composition; whenever someone says "make it fast"
without a target; when CWV or lab metrics are in play.

## When NOT to

Don't invent fake precision ("LCP exactly 1823ms"). Don't set unreachable
global budgets that ignore product class (admin vs marketing). Don't skip
measurement forever after setting targets.

## Clarify first

- **Product class?** Marketing/landing, content, authenticated app, admin table?
- **Critical journeys?** Which interaction must feel instant?
- **Network/device assumption?** Mid-tier mobile? Office desktop?
- **Field vs lab?** Ship gates on p75 field when possible.
- **Bundle ownership?** Who pays for JS bytes on the critical route?

## Method steps

1. **Name critical journeys** (from scoping) — e.g. first content, search typing, submit.
2. **Set Core Web Vitals baselines** (web.dev, p75):
   - **LCP** ≤ **2.5s** (good)
   - **INP** ≤ **200ms** (good)
   - **CLS** ≤ **0.1** (good)
3. **Prefer field INP** (RUM / CrUX) to name *which* interaction is slow; lab
   reproduces after. Without RUM, walk critical journeys during load + after.
4. **Add product budgets** — e.g. route JS KB, API p95 for key calls, time-to-editable.
5. **Map budget → forced moves** (examples):
   - LCP miss → reduce critical JS / SSR / image priority / fewer fonts
   - INP miss → input delay / handler / presentation levers (`cn-fe-rendering-perf`)
   - CLS miss → skeletons with reserved space (`cn-fe-error-ux`)
   - Fat route → split islands (`cn-fe-view-composition`)
   - "Make it fast" via microfrontends → **wrong lever**; stay on budgets first
6. **Write assumptions** (device/network) beside the numbers.
7. **Hand off** — compose skills; revisit budgets when constraints pivot.

## Pitfalls / where it misleads

- **Lab-only optimism** — green Lighthouse, red field INP.
- **One number for all pages** — login shell ≠ data grid.
- **Budget without owner** — nobody drops deps.
- **Chasing render count** instead of INP/LCP.
- **Ignoring CLS** while swapping spinners for content.
- **Architecture fashion as perf fix** — MF/runtime composition usually *worsens*
  LCP (extra waterfalls / duplicate deps); solve bytes and critical path first.

## Dos and don'ts

**Do:** Prefer p75 field targets; tie each miss to a structural lever.  
**Don't:** Quote CWV without saying which journey/page; don't gold-plate admin tools to marketing LCP if product rejects the cost.

## Numbers that matter (starter table)

| Budget | Good starting gate | Forces |
|--------|-------------------|--------|
| LCP p75 | ≤ 2.5s | SSR/priority/critical CSS/JS cut |
| INP p75 | ≤ 200ms | Main-thread / render path |
| CLS p75 | ≤ 0.1 | Reserved layout / font strategy |
| Critical route JS | Team-set (e.g. ≤ 200–300KB gz) | Split / dep audit |
| Key API p95 | Journey-specific | BFF / prefetch / cache |

## Related building blocks

- `cn-fe-requirements-scoping` — *feeds* journeys
- `cn-fe-rendering-perf` — *spends* interaction/load budgets
- `cn-fe-data-fetching` — *spends* API latency budgets
- `cn-fe-error-ux` — *protects* CLS during status swaps

## References

- [web.dev — Web Vitals](https://web.dev/articles/vitals)
- Family loop quantify step: `meta/REASONING-LOOP.md`
