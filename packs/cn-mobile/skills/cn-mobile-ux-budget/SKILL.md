---
name: cn-mobile-ux-budget
description: >
  This skill should be used when the user asks about mobile performance budgets,
  cold start targets, frame budget, jank, package size, memory budget, or how
  fast the app must feel. Set interaction and startup budgets that force
  architecture choices. Use it whenever this concern is active, even if they do
  not name `cn-mobile-ux-budget`.
---

# Mobile UX & performance budgets

Write **numbers that force architecture**: cold start, frames, payload, and
memory. Without budgets, "optimize" is taste. With budgets, lazy init, deferred
work, and list virtualization become justified moves.

Pairs with `cn-fe-ux-budget` for budget *thinking*; mobile owns startup / frame /
binary-size gates.

## When to reach for this

After scoping, before deep composition; whenever someone says "make it fast"
without a target; when cold start, jank, or APK/IPA size is in play.

## When NOT to

Don't invent fake precision ("cold start exactly 847ms"). Don't set unreachable
global budgets that ignore product class (tooling vs consumer feed). Don't skip
measurement after setting targets.

## Clarify first

- **Product class?** Consumer feed, messaging, admin/tool, marketplace?
- **Critical journeys?** First interactive screen, send message, checkout?
- **Device assumption?** Mid-tier Android? Older iPhone?
- **Cold vs warm vs hot?** Ship gates on **cold** (process create); warm/hot are cheaper.
- **TTID vs TTFD?** First frame vs fully interactive — which is red?
- **Binary ownership?** Who pays for SDK / assets on the critical path?

## Method steps

1. **Name critical journeys** (from scoping).
2. **Set starter gates** (team-tuned; examples) — **split startup**, don't collapse to one number:
   - **Cold TTID** (time to initial display / first frame) ≤ **~1.5–2.5s** mid-tier
   - **Cold TTFD** (time to fully drawn / first interactive on critical journey) ≤ **2–3s** mid-tier (tighter for chat)
   - **Frame budget** 16.7ms (60fps) / 8.3ms (120Hz); drop frames = jank
   - **Scroll / list** sustained ≥ 55fps on mid-tier with representative data
   - **Binary / download** team-set (e.g. Δ size per release + hard cap)
   - **Memory** peak / OOM rate on low-RAM devices for critical journeys
   - **Cache RSS / disk cache size** team-set for image + remote disk tiers
3. **Map budget → forced moves**:
   - **TTID miss** → cut process/Application sync work, ContentProvider tax, main-thread
     IO before first frame (`cn-mobile-runtime-perf`)
   - **TTFD miss** (TTID OK) → defer non-critical SDKs after first frame; show cached shell;
     don't block interactive on secondary panels (`runtime-perf` + `remote-state`)
   - Jank → virtualize lists; shrink rebuild/bridge work; move heavy off UI thread
   - Fat binary → code/asset split; drop unused locales/assets; audit SDKs
   - Memory → image decode size; **tiered cache caps**; leak hunt on navigation
4. **Write assumptions** (device/network; cold vs warm lab) beside numbers.
5. **Hand off** — compose skills; revisit when constraints pivot.

## Pitfalls / where it misleads

- **Lab-only optimism** — flagship green, mid-tier red.
- **One number for all screens** — login ≠ feed ≠ camera.
- **Budget without owner** — nobody drops SDKs.
- **Chasing FPS graphs** instead of journey-time + drop-frame rate.
- **Ignoring binary Δ** while adding analytics/AB SDKs every sprint.

## Dos and don'ts

**Do:** Prefer mid-tier field/device lab; tie each miss to a structural lever.  
**Don't:** Quote “cold start” without **TTID vs TTFD** and which journey; don't gold-plate admin tools to consumer startup if product rejects the cost.

## Numbers that matter (starter table)

| Budget | Good starting gate | Forces |
|--------|-------------------|--------|
| Cold **TTID** (first frame) | ≤ ~1.5–2.5s mid-tier | Cut pre-frame sync; splash ≠ work |
| Cold **TTFD** (interactive) | ≤ 2–3s mid-tier | Defer SDKs; cache shell; critical path only |
| Frame time | ≤ 16.7ms @60fps | UI-thread budget; virtualize |
| List scroll | ≥ 55fps sustained | Cell complexity; prefetch policy |
| Release Δ size | Team cap | SDK audit; asset pipeline |
| Low-RAM OOM / kill | Near-zero on critical | Cache caps; image sizes |
| Disk/remote cache age & size | Per family | Bound persist; GC / eviction |

## Related building blocks

- `cn-mobile-requirements-scoping` — *feeds* journeys
- `cn-mobile-runtime-perf` — *spends* frame/startup budgets
- `cn-mobile-networking` — *spends* latency budgets
- `cn-mobile-observability` — *measures* field evidence
- `cn-mobile-app-lifecycle` — *shapes* cold/warm/resume paths

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
