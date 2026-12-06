---
name: cn-fe-error-ux
description: >
  This skill should be used when the user asks about error boundary UX, empty
  states, degraded UI, retry UX, loading skeletons, permission denied screens, or
  offline banners. Design loading/empty/error/permission-denied paths that
  degrade safely. Use it whenever this concern is active, even if they do not
  name `cn-fe-error-ux`.
---

# Error & degraded UX

Design the **non-happy paths** as first-class states: loading, empty, error,
forbidden, offline, partial degradation. Assume every fetch and every widget can
fail — and that bad recovery can amplify outages (retry storms, blank screens).

## When to reach for this

- Specifying skeletons vs spinners vs placeholders.
- Error boundaries vs inline errors; retry/backoff UX.
- Empty lists vs "not found" vs "no permission".
- Degraded mode when a non-critical panel fails.

## When NOT to

- Pure transport retry policy without UI — still pair with `cn-fe-data-fetching`,
  but don't invent product copy there.
- No user-visible failure modes in scope (rare; usually wrong).

## Clarify first

- **What's critical vs optional** on the screen?
- **Blame** — user input, auth, not-found, server, network?
- **Recovery** — retry? edit input? go elsewhere? wait?
- **Data already on screen?** Keep showing stale vs clear?
- **A11y** — announce errors? focus management?

## The options

| Option | Use when |
|--------|----------|
| **Inline status** (default for fields/panels) | Error scoped to one widget |
| **Section placeholder / skeleton** | Known layout; avoid CLS |
| **Page-level empty/error** | Whole view depends on one resource |
| **Error boundary fallback** | Render/subtree throws; isolate blast radius |
| **Global banner / toast** | Cross-cutting: offline, session expiry |
| **Degraded partial UI** | Secondary widgets fail; core journey continues |
| **Blocking deny** | Authz failure; no useful partial |
| **Write conflict / idempotent retry UX** | Double-submit or stale version on mutation |
| **Scoped offline / SW shell** | Explicit offline scope (not implied PWA everything) |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Inline | Precise recovery | Easy to miss if too quiet | Failure blocks the page goal → page-level |
| Skeleton | Stable layout; perceived speed | Fake content risk; long skeleton despair | > budget wait → explicit error/retry |
| Page error | Clear story | All-or-nothing | Only one panel failed → degrade |
| Boundary | Contains render explosions | Coarse; may hide root cause | Prefer prevent/fix errors for expected failures |
| Toast/banner | Non-blocking signal | Easy to ignore; stack spam | Action required → modal/inline |
| Degraded | Journey survives | Inconsistent page; silent missing features | Missing piece is safety-critical |
| Blocking deny | Safe default for authz | Dead end if no next step | Offer request-access / switch account |
| Write conflict UX | Honest recovery on version clash | Extra branch to design | Writes are always create-once with strong idempotency |
| Scoped offline | Predictable degrade; no false "works offline" | Limited journeys | Need full offline product → plan SW + sync explicitly |

## Behavior under stress

- **Retry amplification:** user + auto-retry hammer a dying API.
  *Mitigate:* backoff, disable button, show last error, honor 429.
- **Blank page:** one optional widget throws → whole tree dies.
  *Mitigate:* boundaries around optional islands.
- **Skeleton forever:** pending with no timeout/error path.
  *Mitigate:* timebox against `cn-fe-ux-budget`; transition to error with retry.
- **Phase ≠ domain mix-up:** copy says "已支付" because `submitting` was written
  into `order.status`. *Mitigate:* render domainStatus from server cache;
  interactionPhase only drives spinner/disable (`cn-fe-client-state` /
  `cn-fe-server-state`).
- **Timeout re-enables money CTA:** lost place-order response → Pay clickable again.
  *Mitigate:* enter **reconciling** (poll/GET outcome); keep CTA disabled until
  known terminal or explicit safe retry policy.
- **CLS from late error:** layout jumps when spinner swaps.
  *Mitigate:* reserved space; skeleton matching final layout (geometry = CLS budget).
- **Infinite-append CLS:** next page / feed chunk appears without reserved height
  or shoves a footer. *Mitigate:* next-page skeleton geometry; avoid footer under
  feed (`cn-fe-data-fetching`).
- **Implied offline:** SW caches random APIs; users trust stale mutations.
  *Mitigate:* document offline scope; queue or disable writes offline; version SW.
- **Toast for required recovery:** user misses the only path forward.
  *Mitigate:* blocking/inline CTA when the journey cannot continue.
- **Stale-while-error:** show old data without saying it's stale.
  *Mitigate:* subtle "couldn't refresh" + keep data if policy allows.

**Monitor:** error rate by blame class, retry clicks, time-to-recovery,
boundary hit rate, CLS on status swaps.

## How to apply

1. Map each screen region → critical/optional; list failure blame classes.
2. Pick presentation option per region; define recovery CTA.
3. Align with fetch retry policy (`cn-fe-data-fetching`) — UI must not double-storm.
4. Reserve layout for status (CLS).
5. Stress blank-page, infinite skeleton, retry storm.
6. Platform → provider file.
7. Decision table.

## Dos and don'ts

**Do**
- Make empty ≠ error ≠ forbidden (different copy + CTA).
- Keep stale useful data when refresh fails, and say so.
- Isolate optional widgets with boundaries.
- Give one clear next action on errors.

**Don't**
- Don't use a toast for form-field validation only.
- Don't auto-retry POSTs from the UI layer.
- Don't show a full-page spinner for a sidebar badge failure.
- Don't invent witty empty states that hide a broken API.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Time-to-first-status | Skeleton vs spinner vs nothing |
| Failure blast radius (% of page) | Inline vs page vs degrade |
| Retry budget | Button enablement / backoff |
| CLS on status swap | Skeleton geometry |
| Optional vs critical widgets | Boundary placement |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-fe-data-fetching` — *pairs with* retry/abort policy
- `cn-fe-server-state` — *supplies* stale vs missing semantics
- `cn-fe-view-composition` — *places* boundaries around islands
- `cn-fe-ux-budget` — *timeboxes* how long loading may last

## References

- `references/providers/generic.md`
- `references/providers/react.md`
- `references/deep-dive.md`
