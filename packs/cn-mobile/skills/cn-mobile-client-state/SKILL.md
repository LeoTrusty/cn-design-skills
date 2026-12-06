---
name: cn-mobile-client-state
description: >
  This skill should be used when the user asks about mobile state management,
  Riverpod, Bloc, Redux RN, Compose state, local UI state, form drafts,
  wizard/checkout interaction state machines, status enums vs booleans, or what
  belongs in a global store vs widget state. Own ephemeral UI state and
  interaction phases (not domain lifecycle authority). Use it whenever this
  concern is active, even if they do not name `cn-mobile-client-state`.
---

# Mobile client state

Own data the **UI controls**: visibility, selection, drafts, chrome, prefs.
Decide what must *not* live here (remote authority → `cn-mobile-remote-state`).

Client state is synchronous, session-owned, and never goes stale without the app
knowing. If another device/user or a TTL can change the truth while you stare at
a snapshot, that is **not** client state.

**Ownership:** deep theory *mirrors* `cn-fe-client-state` — keep platform
deltas in providers; do not copy long FE prose.

## When to reach for this

- Choosing where UI data lives (widget / parent / route args / store).
- Debating Context/Provider vs global store, or "do we need Bloc/Redux".
- Form drafts, sheets, selected IDs, wizard steps, theme/locale prefs.
- Cleaning a store that became a dumping ground for API payloads.
- Temptation to "mirror remote cache into the global store for convenience".

## When NOT to

- Authoritative copy is remote/async — `cn-mobile-remote-state` (+ networking).
- Durable offline queue / conflict — `cn-mobile-offline-sync`.
- Only nav graph / deep links — `cn-mobile-navigation`.
- No shared or durable UI concern yet (YAGNI) — keep it local.

## Clarify first

- **Who owns the truth?** Only this session's UI, or a remote system?
- **Domain status vs interaction phase?** Server-owned lifecycle (`paid`, `shipped`)
  ≠ local request/UI phase (`submitting`, `reconciling`). Keep separate fields.
- **Do legal transitions matter?** If `(state, event) → next` must be explicit
  (wizard, checkout place-order, pay/retry/cancel), use a transition table /
  statechart — not parallel booleans.
- **Who else cares?** One leaf, siblings, whole tree, cross-feature?
- **Survive what?** Remount? Process death? Soft kill? Deep link revive?
  Mid-submit kill → resume via **remote domainStatus + reconciling**, not by
  replaying a half-applied local domain migration.
- **Update rate?** Keystrokes / scroll vs rare toggles.
- **Form vs entity?** Field values while editing are client; submitted result is remote.
- **Cheapest home?** Closest owner that still keeps it consistent.

## The options

Placement ladder — climb only when a lower rung fails:

| Option | Use when |
|--------|----------|
| **Local widget state** (default) | One subtree owns it |
| **Lifted parent state** | Siblings must stay in sync; still no global store |
| **Route / deep-link args** | Must revive from navigation / shareable destination |
| **Scoped feature store** | Cross-tree chrome inside one feature; selective subscribe |
| **App-wide ephemeral store** | Rare; cross-feature chrome with frequent updates |
| **Persisted client prefs** | User-owned, survives relaunch (theme, density) — not API entities |

**Not an option here:** stuffing remote lists/entities into Bloc/Redux/Riverpod
"so everyone can read them". Store **`selectedId` / entity ids**; read entities
from `cn-mobile-remote-state`. Copying GET payloads into a client store forces
you to reinvent invalidation, dedupe, and staleness.

### Shape of interactive / workflow state (after placement)

Same vendor-neutral shapes as web (`cn-fe-client-state`); mobile adds kill/resume.

| Shape | Use when |
|-------|----------|
| **Ordinary value / boolean** | Independent facts (sheet open, draft text) |
| **Single status enum / discriminated union** (default for async UI) | `idle \| loading \| success \| error` |
| **Explicit transition table / statechart** | Legal `(state, event)→next` matters: wizard, checkout, payment authorize/retry/cancel |

**Not an option:** parallel booleans for exclusive phases.
**Not an option:** client transition table as **domain** authority — domain
lifecycle is remote (`cn-mobile-remote-state`); client table gates UX only.

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Local | Lowest coupling; easy reset with remount/key | Prop-drilling if many consumers | ≥2 distant consumers need the same live value |
| Lifted parent | Sibling sync without libraries | Parent bottleneck; props noise | Parent is not a natural owner |
| Route args | Revive from deep link / back stack | Ugly/sensitive values in routes | Value is secret, huge, or high-frequency |
| Feature store | Cross-tree + selective subscribe | Indirection; junk-drawer risk | Need multi-team conventions → heavier store |
| App-wide store | Universal access | Everything becomes global | Most keys are remote DTOs → evacuate |
| Persisted prefs | Survives relaunch without backend | Quota, migration, first-frame flash | Must sync across devices → remote state |
| Status enum / DU | Impossible async combos hard to represent | Renames when phases nest | Branching + guards + cancel/retry → transition table |
| Transition table / statechart | Illegal taps have no arrow; double-submit dies in `submitting` | Modeling cost | Single toggle / free text → ordinary state |

## Behavior under stress

- **Render amplification:** high-churn value high in the tree.
  *Mitigate:* push churn down; selective subscribe; don't put keystrokes globally.
- **Impossible states:** parallel booleans drift.
  *Mitigate:* one status enum / sealed class; escalate to transition table when
  events are only legal in some phases.
- **Domain ↔ UI collapse:** one field means both `order.status=paid` and
  `submitting`. *Mitigate:* **domainStatus** (remote) + **interactionPhase**
  (client) + **availableActions** (derived UX; server re-authorizes).
- **Client as domain authority:** UI invents `paid→shipped` without ack.
  *Mitigate:* mutate via networking; update/invalidate remote cache on success;
  client FSM only gates CTAs/steps.
- **Timeout / kill re-opens Pay:** lost response or process death mid-submit →
  second charge invite. *Mitigate:* **reconciling** (GET outcome / session);
  never return to editable submit until terminal known (`cn-mobile-error-ux`,
  `cn-mobile-app-lifecycle`).
- **Duplicated truth:** selected **object** copied beside a list → edits diverge.
  *Mitigate:* store `selectedId`, derive the object.
- **Store as second API cache:** stale UI after mutations.
  *Mitigate:* delete those fields; own them in `cn-mobile-remote-state`.
- **Migrate-by-touch without ownership cut:** "god" widgets split only when edited,
  still dump GET payloads into the same store.
  *Mitigate:* evacuate remote DTOs first; then split islands
  (`cn-mobile-screen-composition`).
- **Process death wipe:** draft/wizard lost on kill.
  *Mitigate:* decide lifetime with `cn-mobile-app-lifecycle`; persist only what product requires.
  Deep-link into a wizard step must be **gated** by the same transition rules.
- **Client-only validation as security:** device checks passed, server accepts junk.
  *Mitigate:* client validates for UX; authoritative checks on server (`cn-mobile-security`).

**Monitor:** subscriber fan-out, update frequency, store key growth, % keys that are remote DTOs.

## How to apply

1. **Classify ownership** — client vs remote. If remote → `cn-mobile-remote-state`.
2. **Pick the lowest rung** that meets share/survive needs.
3. **Shape the state** — IDs not object clones; ordinary / status enum /
   transition table; keep domainStatus out of interactionPhase.
4. **Set lifetime** — remount? process death? route? Write it down.
5. **Stress** amplification, impossible states, domain↔UI collapse,
   double-submit/reconcile after kill, duplication, bad remote cache.
6. Platform → `references/providers/<platform>.md`.
7. Decision table.

## Dos and don'ts

**Do**
- Default to local; lift before global store.
- Keep form drafts local until abandon-recovery is a product requirement.
- Split rarely-changing globals from high-churn chrome.
- For workflows: **values** in context/store; **phases/steps** in enum/table;
  derive CTAs from domain status — hide ≠ authorize.

**Don't**
- Don't put API entities, cursors, or mutation status in a client store by default.
- Don't sync remote-cache → global store on every fetch success.
- Don't name Bloc/Riverpod/Redux before placement and shape are clear.
- Don't use a statechart for a single open/closed sheet or free-text field.
- Don't claim the on-device transition table replaces server domain validation.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Consumers of one value | 1 → local; siblings → lift; many distant → feature store |
| Updates / second | High → local or selective store |
| Must survive process death? | Yes → explicit persist + lifecycle; No → memory |
| Must revive from deep link? | Yes → route args / remote id; No → memory |
| % store keys that are remote DTOs | Rising → mis-owned remote state; evacuate |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-remote-state` — *pairs with* (ownership boundary)
- `cn-mobile-networking` — *feeds* remote snapshots; not modal flags
- `cn-mobile-offline-sync` — *escalates* durable writes / conflicts
- `cn-mobile-navigation` — *owns* route-arg mechanics once you chose that rung
- `cn-mobile-screen-composition` — *constrains* where state lives in the tree
- `cn-mobile-runtime-perf` — *escalates* when subscriber/rebuild fan-out hurts
- `cn-mobile-app-lifecycle` — *defines* survive-kill / restore policy
- `cn-mobile-error-ux` — *consumes* local status enums

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
- Mirror theory: `cn-fe-client-state`
