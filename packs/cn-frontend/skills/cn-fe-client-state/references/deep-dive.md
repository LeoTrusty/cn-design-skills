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

## EVAL-ONLY (do not paste into answers as filler)

Library API trivia, "list every state manager", and memorized Redux middleware
order belong in evals — not in design recommendations.

## Source notes (raw material → validated)

| Source | Used for | Strength |
|--------|----------|----------|
| react.dev Managing State / State Structure | Ladder + shape rules | **Authoritative** |
| TanStack query discussion #10602 | Server-state definition | **Authoritative** (library maintainers' framing) |
| TkDodo Practical React Query | Paradigm: stop treating server data as client store | Strong practitioner (validate against RQ docs) |
| Redux FAQ Organizing State | When global store is justified | **Authoritative** for Redux; forces are generic |
| 掘金/面试合集（状态演进、Query↔Zustand） | Trap phrasing + drills | **Raw** — never sole authority |
