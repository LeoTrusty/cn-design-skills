# Mobile client state — deep dive

Keep `SKILL.md` lean. Theory **mirrors** `cn-fe-client-state` deep-dive; this
file holds mobile-delta drills that still change decisions.

## Presentation / interaction FSM ≠ backend domain FSM

Same three layers as web:

| Layer | Owner | Example | Client may… |
|-------|-------|---------|-------------|
| **domainStatus** | Server (`cn-mobile-remote-state`) | `order.status` | Display; derive UX actions |
| **interactionPhase** | Client (this skill) | `editing \| submitting \| reconciling \| failed` | Gate double-submit; loaders |
| **availableActions** | Derived (UX) | pay/cancel from status×role | Hide/disable; **server authorizes** |

Backend owns illegal **domain** migrations. The app owns interaction consistency
across weak network, backgrounding, and process death.

### Mobile-specific stress

| Failure | Wrong fix | Design fix |
|---------|-----------|------------|
| Kill mid-`submitting` | Replay local `paid` | On resume: read remote + enter **reconciling** |
| Deep link `/checkout/pay` with invalid address | Honor URL blindly | Machine **gates** route; redirect to legal step |
| Outbox pending shown as domain `paid` | Collapse layers | Pending chip = interaction/outbox; domainStatus from remote/ACK (`offline-sync` + `error-ux`) |
| OEM kills BG upload | Promise "always syncing" | Durable outbox + honest pending (`app-lifecycle`) |

### When a transition table earns its keep

Wizard/checkout/payment with guards, cancel, retry — same bar as web. Skip for
sheets and free-text. Prefer status enum first; escalate when nesting/guards appear.

Wizard tip: **phases** are states; **field values** are context. Going back must
not wipe typed data. Persist drafts only when product requires kill-survival.

## Interview-shaped drills

| Prompt | Decision-changing answer |
|--------|---------------------------|
| "Bloc vs Riverpod for order status?" | Wrong first question — place ownership + shape (enum vs table); library after |
| "Survive kill during pay?" | Reconciling from remote session/outcome; never re-enable Pay from memory alone |
| "Shared KMP state machine?" | Shared **model** (statuses/events/transitions) ok; platform banners/CTAs stay providers |

## Source notes

| Source | Used for | Strength |
|--------|----------|----------|
| Mirror: `cn-fe-client-state` deep-dive | Three-layer + FSM heuristics | Pack mirror |
| Stately XState modeling / why | Event legality; when not to FSM | Modeling heuristics |
| 阿里云 — 订单页可验证状态机 | domain vs view phase; client ≠ authz | Practitioner |
