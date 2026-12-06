# Client state — deep dive

Keep `SKILL.md` lean. This file holds structure mechanics and interview-shaped
drills that still change design decisions.

## Structure principles (from React docs, stack-agnostic)

1. **Group related state** — fields that always change together belong in one value.
2. **Avoid contradictions** — replace `isSending` + `isSent` with
   `status: 'editing' | 'sending' | 'sent'`.
3. **Avoid redundant state** — if it can be computed during render, it is not state.
4. **Avoid duplication** — store `selectedId`, derive the entity from the list/map.
5. **Avoid deep nests** — normalize to id→entity maps when updates target leaves.

These are the same instincts as normalizing a database: fewer ways to go out of sync.

## Client vs server — precise cut

**Server state** (TanStack framing): authoritative copy lives remotely (or any
async source you don't own); the UI holds a **snapshot** that can go stale without
notification; multiple writers may exist.

**Client state:** modal open, active tab, search-box draft, sidebar width — you own
it; it is sync; it does not silently rot.

Carts, profiles, and feed items are usually server state even if mirrored on the
client. Theme preference is client (or synced prefs = hybrid with a server copy).

## Presentation / interaction FSM ≠ backend domain FSM

Backend domain machines (order `pending_payment → paid → shipped`) own **truth and
illegal migration rejection** in the datastore/service. Frontend/app machines own
**interaction consistency**: which step you are on, whether a request is in flight,
whether a lost response must reconcile before inviting another pay click.

| Layer | Owner | Example | Client may… |
|-------|-------|---------|-------------|
| **domainStatus** | Server (`cn-fe-server-state`) | `order.status` | Display; derive UX actions; never invent migrations as SoT |
| **interactionPhase** | Client (this skill) | `editing \| submitting \| reconciling \| failed` | Gate double-submit; drive loaders/retry |
| **availableActions** | Derived (UX) | pay/cancel from status×role | Hide/disable; **server still authorizes** |

Collapse any two layers into one field and you get "已支付 still shows 待支付" /
"取消 still clickable after pay" class bugs.

### When a transition table earns its keep

- Multi-step wizards with **guards** and non-linear `EDIT_STEP` / branch skips.
- Checkout **place-order**: `editing → submitting → placed | declined | reconciling`.
- Async work where **events are phase-scoped** (retry only from `failed`).

Skip for open/closed menus and free-text drafts. Prefer a status enum before a
full statechart; escalate when nesting/guards appear.

Wizard tip: **phases/steps** are states; **field values** live in context — going
back must not wipe typed data. URL may express intended step; the machine **gates**
illegal deep-links (address invalid → refuse `payment`).

### Race / timeout (design rule)

After a money/idempotent submit times out: enter **reconciling** (GET session/
outcome), do **not** return to editable Pay. Exactly-once lives on the server
session; the client FSM only refuses a second invite.

## Interview-shaped drills → design answers

Use these as **clarify prompts**, not as flashcards to recite library APIs.

| Prompt | Decision-changing answer |
|--------|---------------------------|
| "Context vs Redux/Zustand?" | Context = DI + rare broadcast; store = selective subscribe / cross-tree chrome; neither replaces server cache |
| "What goes in global state?" | Only what multiple distant consumers need live; climb the placement ladder; default local |
| "Why not put API data in Redux/Zustand?" | You don't own it; you rebuild fetch/dedupe/stale/retry poorly — use server-state tooling |
| "Can I sync Query → Zustand?" | No by default — store ids; read entities from the query cache |
| "State lifting?" | Sync siblings via closest common parent before inventing a store |
| "How to avoid stale UI selection?" | Store IDs; derive objects; reset with `key` when identity changes |
| "Form state in the store?" | Local until product needs cross-route draft recovery or multi-step orchestration |
| "Is Context a state manager?" | No — it distributes a value; state still lives in a hook/store |
| "Order page as a state machine?" | Split domainStatus (server) vs interactionPhase (client); transition table for UX; server still rejects illegal migrations |
| "Why not isLoading + isError flags?" | Impossible combos; use one status enum — escalate to statechart when event legality matters |
| "Do we need XState?" | When ordered async + guards + cancel/retry; not for a boolean menu — library is optional; the **model** is required |

## EVAL-ONLY (do not paste into answers as filler)

Library API trivia, "list every state manager", memorized Redux middleware order,
and XState actor syntax catalogs belong in evals — not in design recommendations.

## Source notes (raw material → validated)

| Source | Used for | Strength |
|--------|----------|----------|
| react.dev Managing State / State Structure | Ladder + shape rules | **Authoritative** |
| TanStack query discussion #10602 | Server-state definition | **Authoritative** (library maintainers' framing) |
| TkDodo Practical React Query | Paradigm: stop treating server data as client store | Strong practitioner (validate against RQ docs) |
| Redux FAQ Organizing State | When global store is justified | **Authoritative** for Redux; forces are generic |
| Stately / XState "why / choose / modeling" | When FSM vs ordinary state; event legality | **Authoritative** for modeling heuristics (not a default lib pick) |
| 阿里云开发者社区 — 订单页可验证状态机 | domain vs view phase; transition table; client ≠ authz | Strong practitioner (cross-check with domain ownership) |
| 掘金/面试合集（状态演进、Query↔Zustand） | Trap phrasing + drills | **Raw** — never sole authority |
