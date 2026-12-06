---
name: cn-mobile-error-ux
description: >
  This skill should be used when the user asks about mobile error UX, offline
  banner, permission denied UX, empty states, retry UX, or degraded UI on apps.
  Design loading/empty/error/permission-denied paths that degrade safely. Use it
  whenever this concern is active, even if they do not name `cn-mobile-error-ux`.
---

# Mobile error UX

Design **non-happy paths** as first-class states: loading, empty, error,
forbidden, offline, permission denied, partial degradation. Assume every fetch,
permission, and widget can fail — and bad recovery can amplify outages.

Mirrors `cn-fe-error-ux` with offline / permission / process-death deltas.

## When to reach for this

- Skeletons vs spinners; inline vs full-screen errors; retry UX.
- Empty lists vs not-found vs no permission vs offline.
- Degraded mode when a non-critical panel fails.
- Pending/failed outbox visibility (compose with offline-sync).

## When NOT to

- Pure transport retry policy without UI — pair with `cn-mobile-networking`.
- Conflict merge policy — `cn-mobile-offline-sync` (this block surfaces it).
- No user-visible failure modes in scope (rare; usually wrong).

## Clarify first

- **Critical vs optional** on the screen?
- **Blame** — input, auth, permission, not-found, server, network, offline?
- **Recovery** — retry? open settings? edit input? wait for sync?
- **Data already on screen?** Keep stale vs clear?
- **A11y** — announce errors? focus order? (`cn-mobile-a11y`)

## The options

| Option | Use when |
|--------|----------|
| **Inline status** (default for fields/panels) | Error scoped to one widget |
| **Section skeleton / placeholder** | Known layout; avoid jump |
| **Screen-level empty/error** | Whole view depends on one resource |
| **Error boundary / isolate fallback** | Render/subtree throws; isolate blast radius |
| **Global banner** | Cross-cutting: offline, session expiry |
| **Degraded partial UI** | Secondary widgets fail; core journey continues |
| **Blocking deny** | Authz / permission failure; no useful partial |
| **Permission rationale → settings** | OS permission denied; recoverable via settings |
| **Pending / sync status** | Outbox not yet confirmed |
| **Stale-with-warning** | Show cached data; admit refresh failed |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Inline | Precise recovery | Easy to miss | Failure blocks goal → screen-level |
| Skeleton | Stable layout; perceived speed | Fake content; endless skeleton | > budget wait → explicit error/retry |
| Screen error | Clear story | All-or-nothing | Only one panel failed → degrade |
| Boundary | Contains render explosions | Coarse | Prefer typed errors for expected failures |
| Banner | Non-blocking signal | Ignored; spam | Action required → blocking/inline CTA |
| Degraded | Journey survives | Inconsistent screen | Missing piece is safety-critical |
| Blocking deny | Safe default | Dead end | Offer request-access / switch account |
| Permission path | Honest OS recovery | Extra hop | Soft feature → degrade without settings |
| Pending status | Trustworthy sync UX | Noise if overused | Instant online confirms → hide |
| Stale-with-warning | Useful continuity | User may miss staleness | Safety-critical freshness → block |

## Behavior under stress

- **Retry amplification:** user + auto-retry hammer a dying API.
  *Mitigate:* backoff, disable CTA, show last error, honor 429 (`networking`).
- **Blank screen:** one optional widget throws → whole tree dies.
  *Mitigate:* boundaries around optional islands (`screen-composition`).
- **Skeleton forever:** pending with no timeout/error path.
  *Mitigate:* timebox against `ux-budget`; transition to error with retry.
- **Phase ≠ domain mix-up:** copy says "已支付" because `submitting` was written
  into `order.status`. *Mitigate:* domainStatus from remote cache;
  interactionPhase only drives spinner/disable (`client-state` / `remote-state`).
- **Timeout / kill re-enables money CTA:** lost place-order or process death →
  Pay tappable again. *Mitigate:* **reconciling** (poll/GET outcome); keep CTA
  disabled until terminal or explicit safe retry (`app-lifecycle`).
- **Toast for required recovery:** user misses the only path forward.
  *Mitigate:* blocking/inline CTA when journey cannot continue.
- **Fake offline-complete:** writes look done while only queued.
  *Mitigate:* pending vs confirmed; never imply server ACK early
  (`cn-mobile-offline-sync` owns queue; this block owns the wording).
- **Empty = error = offline = permission:** one generic "出错了" for all.
  *Mitigate:* separate blame classes + CTAs (open settings vs retry vs wait sync).
- **Permission loop:** deny → feature broken with no settings path.
  *Mitigate:* rationale + deep link to settings + degrade alternative.

**Monitor:** error rate by blame class, retry taps, time-to-recovery,
permission conversion, pending age shown to users.

## How to apply

1. Map each region → critical/optional; list blame classes (include permission/offline).
2. Pick presentation per region; define recovery CTA.
3. Align with networking retry and outbox — UI must not double-storm.
4. Reserve layout for status (no jump).
5. Stress blank screen, infinite skeleton, retry storm, fake-complete.
6. Platform → provider.
7. Decision table.

## Dos and don'ts

**Do**
- Make empty ≠ error ≠ forbidden ≠ offline ≠ permission-denied.
- Keep stale useful data when refresh fails, and say so.
- Isolate optional widgets; give one clear next action.

**Don't**
- Don't use a toast for field validation only.
- Don't auto-retry POSTs from the UI layer.
- Don't show a full-screen spinner for a badge failure.
- Don't claim "saved" for outbox-pending mutations.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Time-to-first-status | Skeleton vs spinner |
| Failure blast radius | Inline vs screen vs degrade |
| Retry budget | CTA enablement / backoff |
| Permission grant rate | Rationale / settings investment |
| Pending age | When to escalate urgency |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-networking` — *pairs with* retry/abort policy
- `cn-mobile-remote-state` — *supplies* stale vs missing semantics
- `cn-mobile-offline-sync` — *supplies* pending/conflict states
- `cn-mobile-screen-composition` — *places* boundaries around islands
- `cn-mobile-ux-budget` — *timeboxes* loading
- `cn-mobile-a11y` — *announces* errors / focus
- `cn-mobile-app-lifecycle` — *creates* interrupted-flow states

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
