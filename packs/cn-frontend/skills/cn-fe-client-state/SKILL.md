---
name: cn-fe-client-state
description: >
  This skill should be used when the user asks about client state, local UI state,
  React state management, context vs store, lifting state, form draft state,
  wizard/checkout interaction state machines, status enums vs booleans, or
  "what belongs in Redux/Zustand vs component state". Own ephemeral UI state and
  interaction phases (not domain lifecycle authority). Use it whenever this
  concern is active, even if they do not name `cn-fe-client-state`.
---

# Client state

Own data the **UI controls**: visibility, selection, drafts, chrome, prefs.
Decide what must *not* live here (remote authority → `cn-fe-server-state`).

Client state is synchronous, session-owned, and never goes stale without the app
knowing. If another user or a TTL can change the truth while you stare at a
snapshot, that is **not** client state.

## When to reach for this

- Choosing where a piece of UI data should live (component / parent / URL / store).
- Debating Context vs global store, or "do we need Redux".
- Form drafts, modals, sidebars, selected IDs, wizard steps, theme/locale prefs.
- Cleaning a store that has become a dumping ground for API payloads.
- Temptation to "mirror React Query / SWR results into Zustand for convenience".

## When NOT to

- The data's authoritative copy is remote and async — use `cn-fe-server-state`
  (+ `cn-fe-data-fetching` for how to load it).
- The only question is URL shape / deep links — use `cn-fe-routing`.
- No shared or durable UI concern yet (YAGNI) — keep it local and move on.

## Clarify first

- **Who owns the truth?** Only this session's UI, or a remote system?
- **Domain status vs interaction phase?** Server-owned lifecycle (`paid`, `shipped`)
  is **not** the same as local request/UI phase (`submitting`, `reconciling`).
  Keep them separate fields; never one string that means both.
- **Do legal transitions matter?** If `(state, event) → next` must be explicit
  (wizard steps, checkout place-order, pay/retry/cancel), shape as a transition
  table / statechart — not a pile of booleans.
- **Who else cares?** One leaf, siblings, whole tree, or shareable across users/tabs?
- **Survive what?** Remount? Refresh? Share link? Back button?
- **Update rate?** Keystrokes / drag vs rare toggles (drives re-render cost).
  High-frequency pointer/drag often wants a **ref**, not reactive state.
- **Form vs entity?** Field values while editing are client; submitted result is server.
- **Cheapest home?** Closest owner that still keeps it consistent.

## The options

Placement ladder — climb only when a lower rung fails:

| Option | Use when |
|--------|----------|
| **Local component state** | One subtree owns it; default for almost everything |
| **Lifted parent state** | Siblings must stay in sync; still no global store |
| **URL / route state** | Must be shareable, bookmarkable, or back-button correct |
| **Broadcast channel** (Context-like) | Tree-wide, **rarely changing** (theme, locale, auth display) |
| **Ephemeral client store** | Cross-tree chrome with frequent updates or selective subscribe |
| **Persisted client prefs** | User-owned, survives reload (theme, density, sidebar width) |

**Not an option here:** stuffing remote lists/entities into a client store "so
everyone can read them". That is a server-state cache with the wrong tool.
Store **`selectedId` / entity ids** in client state; read the entity from the
server cache. Copying Query results into Zustand forces you to reinvent
invalidation, dedupe, and staleness.

**Three-tier reminder:** URL (shareable UI) → client store (ephemeral chrome) →
server cache (API truth). Ownership test: after refresh offline, who still holds
the truth?

### Shape of interactive / workflow state (after placement)

Placement answers *where* state lives. This table answers *how* exclusive phases
and workflows are modeled (vendor-neutral; XState/reducer/enum are implementations).

| Shape | Use when |
|-------|----------|
| **Ordinary value / boolean** | Independent facts (open menu, draft text) — few transitions |
| **Single status enum / discriminated union** (default for async UI) | Mutually exclusive phases: `idle \| loading \| success \| error` |
| **Explicit transition table / statechart** | Legal `(state, event)→next` matters: multi-step wizard, checkout submit, payment authorize/retry/cancel, branching paths with guards |

**Not an option:** parallel booleans for exclusive phases (`isLoading && isError && isSuccess`).
**Not an option:** treating a **client** transition table as the **domain** authority —
domain lifecycle lives in `cn-fe-server-state` (API/DB); the client table mirrors
contract for UX consistency and makes illegal UI moves unrepresentable.

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Local | Lowest coupling; easy reset with remount/`key` | Prop-drilling if many consumers appear | ≥2 distant consumers need the same live value |
| Lifted parent | Sibling sync without libraries | Parent becomes a bottleneck; props noise | Parent is not a natural owner, or depth > ~3 hops of pure plumbing |
| URL | Share/refresh/back for free; IA stays honest | Ugly or sensitive values in the address bar | Value is secret, huge, or high-frequency (typing) |
| Broadcast channel | Avoids prop drilling for stable globals | Any change re-renders **all** subscribers | Value updates often, or subscribers need field-level selectivity |
| Ephemeral store | Cross-tree + selective subscribe; testable | Indirection; risk of becoming a junk drawer | Need time-travel, hard middleware pipeline, or multi-team conventions → heavier store |
| Persisted prefs | Survives reload without a backend | Quota, migration, privacy, hydration flicker | Pref must sync across devices → it became server state |
| Status enum / DU | Impossible async combos become hard to represent | Must rename when phases grow / nest | Branching + guards + cancel/retry rules → transition table |
| Transition table / statechart | Illegal clicks/events have no arrow; double-submit dies in `submitting` | Modeling cost; overkill for open/closed | Behavior is a counter/text field / single toggle → ordinary state |

## Behavior under stress

- **Render amplification:** a high-churn value in a broad channel forces large
  subtrees to re-render. *Mitigate:* push churn down to local state; split
  channels; selective subscribe; don't put keystrokes in a tree-wide store.
- **Impossible states:** parallel booleans (`isOpen` + `isLoading` + `isError`)
  drift. *Mitigate:* one status enum / discriminated union; escalate to a
  transition table when events are only legal in some phases.
- **Domain ↔ UI collapse:** one field means both `order.status=paid` and
  `submitting`. *Mitigate:* three layers — **domainStatus** (server snapshot) +
  **interactionPhase** (client) + **availableActions** (derived from status×role
  for UX only; server re-authorizes).
- **Client as domain authority:** UI invents `paid→shipped` without API ack.
  *Mitigate:* mutations go through the edge; on success update/invalidate server
  cache; client FSM only gates buttons/steps (`cn-fe-server-state`).
- **Timeout re-opens Pay:** lost response → user pays again. *Mitigate:* after
  place-order timeout enter **reconciling** (poll/GET outcome), never return to
  editable submit (`cn-fe-error-ux`).
- **Duplicated truth:** selected **object** copied beside a list → edits diverge.
  *Mitigate:* store `selectedId`, derive the object (normalize).
- **Store as second API cache:** stale UI after mutations, duplicate loading
  flags. *Mitigate:* delete those fields; own them in `cn-fe-server-state`.
- **Hydration / persist mismatch:** persisted prefs flash wrong theme on first
  paint. *Mitigate:* default → read → apply; or block paint for critical prefs only.
- **Lost draft / wrong recipient:** remount preserves when you needed reset (or
  the reverse). *Mitigate:* explicit `key` boundaries; decide draft lifetime up front.
- **Client-only validation as security:** browser checks passed, server accepts junk.
  *Mitigate:* client validates for UX; **authoritative validation at API/DAL**
  (`cn-fe-web-security` / server). Keep field drafts here; submitted entity in
  server state after success.
- **Submit without draft policy:** navigation wipes half-filled forms.
  *Mitigate:* decide remount/`key` vs persist-draft; warn on unload for dirty forms.

**Monitor (design-time proxies):** subscriber count per value, update frequency,
prop-drill hop count, store key count growth, % of store keys that are remote DTOs.

## How to apply

1. **Classify ownership** — client vs server (see Clarify). If remote authority,
   stop and hand off to `cn-fe-server-state`.
2. **Pick the lowest rung** on the placement ladder that meets share/survive needs.
3. **Shape the state** — related fields together; no redundant/derived copies;
   IDs not object clones; pick **ordinary / status enum / transition table**;
   keep domainStatus out of interactionPhase; prefer flat over deep nests.
4. **Set lifetime** — remount reset? refresh? persist? URL? Write it down.
5. **Stress** — walk render amplification, impossible states, domain↔UI collapse,
   double-submit / reconcile, duplication, and "did we invent a bad server cache?".
6. If a platform is named, read `references/providers/<platform>.md`.
7. Answer with a `Decision | Solves | Worsens | Change it when…` table.

## Dos and don'ts

**Do**
- Default to local state; lift before reaching for a global store.
- Put shareable navigation UI in the URL (`cn-fe-routing`).
- Derive during render; keep stored state minimal.
- Keep form draft state local until abandon-recovery is a product requirement.
- Split "rarely changing globals" from "high-churn chrome".
- For workflows: put **values** in context/store; put **phases/steps** in the
  enum/table; derive action buttons from domain status — hide ≠ authorize.

**Don't**
- Don't put API entities, pagination cursors, or mutation status in a client store
  by default — that belongs to server-state tooling.
- Don't sync server-cache → Zustand on every fetch success (the 2026 interview trap).
- Don't use a broadcast channel as a general-purpose store for frequent updates.
- Don't treat Context as a "state library" — it is tree DI; state still lives in a
  hook/store, and every consumer re-renders on value identity change.
- Don't mirror props into state "just in case".
- Don't name a library before the placement and shape decisions are clear.
- Don't use a statechart for a single open/closed toggle or a free-text field.
- Don't claim the browser transition table replaces server domain validation.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Consumers of one value | 1 → local; siblings → lift; many distant → store/URL |
| Updates / second | High → local or selective store; never broad channel |
| Prop-drill hops of pure plumbing | Roughly >3 → channel or store |
| Must survive refresh / share? | Yes → URL or persist; No → memory is fine |
| Persist payload size | Keep prefs tiny; large drafts need quota + migration plan |
| % store keys that are remote DTOs | Rising → mis-owned server state; evacuate |

## Choosing a provider

Default to the generic recipe above. If the user names a platform, read
`references/providers/<platform>.md`. If no file exists, the generic recipe is
the answer — do not invent APIs.

## Related building blocks

- `cn-fe-server-state` — *pairs with* (ownership boundary: remote vs UI-owned)
- `cn-fe-data-fetching` — *feeds* server snapshots; not a place for modal flags
- `cn-fe-routing` — *owns* URL-as-state mechanics once you chose the URL rung
- `cn-fe-view-composition` — *constrains* where state naturally lives in the tree
- `cn-fe-rendering-perf` — *escalates* when subscriber/render fan-out is the pain
- `cn-fe-error-ux` — *consumes* local status enums for loading/empty/error UI

## References

- `references/providers/generic.md` — vendor-neutral placement notes
- `references/providers/react.md` — React / Next mapping
- `references/deep-dive.md` — structure principles & interview-shaped drills
- React docs: [Managing State](https://react.dev/learn/managing-state),
  [Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure)
- TanStack Query discussion: [What precisely is "server state"?](https://github.com/TanStack/query/discussions/10602)
- TkDodo: [Practical React Query](https://tkdodo.eu/blog/practical-react-query) (client vs server paradigm)
- Redux FAQ: [Organizing State](https://redux.js.org/faq/organizing-state)
