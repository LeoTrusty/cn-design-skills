---
name: cn-mobile-requirements-scoping
description: >
  This skill should be used when the user asks about mobile requirements, platform
  matrix, offline scope, store constraints, permission scope, or clarifying a vague
  "design this app" prompt. Turn a vague app ask into functional scope, platform
  gates, and explicit out-of-scope. Use it whenever this concern is active, even if
  they do not name `cn-mobile-requirements-scoping`.
---

# Requirements scoping (mobile)

Turn a vague app ask into three lists: **what the product does on device**,
**numbers/qualities that shape architecture**, and **explicit out-of-scope**.
Skipping this is how designs solve the wrong app on the wrong platforms.

## When to reach for this

Step 1 of open-ended mobile design; broad prompts ("design a chat app");
mid-design when a new platform/offline/permission constraint appears. Reflex to
open Bloc/Riverpod/Navigation before stating journeys is the trigger.

## When NOT to

Don't interrogate forever — enough clarity for a first hypothesis. Don't accept
every nice-to-have (YAGNI). Don't re-scope on every clarifying nudge. Single
component choice with clear constraints → that component skill directly.

## Clarify first

- **Who / which clients?** Consumer vs internal; iOS / Android / both?
- **Delivery shape?** Pure native, hybrid WebView, RN/Flutter, KMP domain, and/or
  Compose Multiplatform UI — name what is in MVP vs deferred (see matrix below).
- **Core journeys (2–4)?** Verb-first: open → browse → edit → sync.
- **Screens for MVP?** Name them; mark native vs hybrid destinations.
- **Offline?** Read-only cache, write queue, or online-only?
- **Permissions?** Camera, location, notifications, contacts — which block MVP?
- **Store / compliance?** Review gates, encryption, age rating, region.
- **Budgets?** Cold start / frame targets (hand to `cn-mobile-ux-budget`).

If unanswered, **write assumptions aloud** and proceed.

## Platform matrix (delivery shape)

Fill this early — stack religion without a matrix is a scoping miss.

| Shape | Use when | Defer / avoid when |
|-------|----------|--------------------|
| **Pure native** (SwiftUI/UIKit + Android Views/Compose) | Core money/auth journeys; deepest OS APIs; a11y-critical | Content that must ship daily without binary |
| **Hybrid WebView host** | Ops/marketing/mid-tier H5; web team owns UI; native owns chrome/bridge | Checkout/core; untrusted arbitrary URLs with injected session → `cn-mobile-hybrid-webview` |
| **RN / Flutter** | One UI codebase; product accepts bridge/runtime tax | Hard real-time UI + heavy platform views without budget |
| **KMP shared domain** (not full UI) | Share models/use-cases/outbox; keep UI platform | Pretending WebView/BG quotas are shared |
| **Compose Multiplatform UI** | UI share is an explicit product bet with measured deltas | Assuming CMP removes WKWebView vs Android WebView / store differences |

Rules of thumb:

- Default **core journeys → native or primary UI stack**; **content/ops → hybrid** only with allowlist + bridge versioning.
- **KMP ≠ CMP** — shared domain/outbox is not the same decision as shared Compose UI.
- Hybrid destinations still appear on the nav map; hand host details to
  `cn-mobile-hybrid-webview`.

## Method steps

1. **Restate in one sentence** — product + primary actor + core outcome.
2. **Functional list** — user-visible capabilities (no "use Realm/Bloc").
3. **Platform matrix** — OS/form factors **and** delivery shape (native / hybrid /
   RN|Flutter / KMP / CMP); what is explicitly deferred.
4. **Rank & cut** — 2–4 MVP capabilities; defer the rest explicitly.
5. **Screen + nav map** — MVP destinations (tag hybrid vs native) + empty/error/deny/offline paths.
6. **Non-functionals** — budgets, offline class, permissions, i18n, a11y bar; numbers over adjectives.
7. **Delivery tracks** — behavior/contract (AC, API, tests) vs visual (design intake).
8. **Out-of-scope list** — named exclusions (watchOS, tablet-only IA, full CRDT, CMP-all-UI, …).
9. **Confirm the three lists** — contract for the rest of the loop.

Hand budgets to `cn-mobile-ux-budget`; offline class to `cn-mobile-offline-sync`
(or "online-only" assumption); hybrid hosts to `cn-mobile-hybrid-webview`; then
compose building blocks.

## Pitfalls / where it misleads

- **Solution-shaped requirements** ("we need KMP") — rewrite as shared-domain need.
- **CMP = KMP confusion** — UI share vs domain share are different ladders.
- **Hybrid by habit** — WebView without allowlist/bridge/open budget is not a shape.
- **Unquantified NFRs** ("fast", "works offline") — force a number or offline class.
- **Silent permission / deny paths** — happy path only fails store review & UX.
- **Platform sprawl** — three stacks before one journey ships.
- **Offline as marketing adjective** — without read/write/conflict class.
- **Store constraints ignored** — background modes, encryption, tracking labels.

## Dos and don'ts

**Do:** Write assumptions; keep lists short; name out-of-scope platforms, delivery
shape, and offline class.  
**Don't:** Produce a finished module tree from scoping alone; don't equate CMP with
"all Android/iOS differences gone."

## Related building blocks

- `cn-mobile-ux-budget` — *quantifies* cold-start / frame targets next
- `cn-mobile-design` — *orchestrates* after scope is written
- `cn-mobile-hybrid-webview` — *hosts* when matrix picks hybrid destinations
- `cn-mobile-error-ux` — *consumes* empty/deny/offline paths named here
- `cn-mobile-offline-sync` — *escalates* when offline class ≠ online-only
- `cn-mobile-navigation` — *consumes* screen / deep-link map
- `cn-mobile-scaling-evolution` — *climbs* share ladder (KMP/CMP) with force

## References

- Family loop: `meta/REASONING-LOOP.md`
- Sibling: `cn-fe-requirements-scoping` (web; different gates)
