---
name: cn-mobile-navigation
description: >
  This skill should be used when the user asks about mobile navigation, stack
  navigator, tab bar, deep links, Flutter routes, Compose navigation, back stack,
  or App/Universal Links. Choose stack/tab/graph navigation and deep-link strategy.
  Use it whenever this concern is active, even if they do not name
  `cn-mobile-navigation`.
---

# Mobile navigation

Make destinations the **addressable contract** of the app: which screen, which
entity, which shareable entry. Navigation defines back-stack behavior, deep
links, and which UI state belongs in the route vs memory (`cn-mobile-client-state`).

Mirrors `cn-fe-routing` forces with stack/tab/deeplink deltas (no SEO crawl).

## When to reach for this

- Designing tab/stack/graph IA; list→detail; modal/sheet as destinations.
- Choosing what belongs in route args vs ephemeral state.
- Auth gates, deep links, App Links / Universal Links trust.

## When NOT to

- Ephemeral chrome that must not be revived (one-gesture sheet) — client state.
- Feature island / DS split — `cn-mobile-screen-composition` (compose with shells).
- Fetch policy — `cn-mobile-networking` / `remote-state` (nav only supplies keys).

## Clarify first

- **Back / recreate** — must this UI revive from back stack or deep link?
- **Entity identity** in path/args vs query-like params?
- **Shell ownership** — which chrome persists across child destinations?
- **Authz** — public, login, role-gated?
- **Deep link trust** — who may open this destination? (`cn-mobile-security`)
- **Modal vs destination** — shareable/stack-worthy or local overlay?

## The options

| Option | Use when |
|--------|----------|
| **Single stack** | Few screens; linear flows |
| **Tabs + nested stacks** (default for apps) | Parallel top-level tasks; each tab owns history |
| **Graph / typed routes** | Larger apps; compile-time destinations |
| **Path/args for identity** | Canonical entity screens |
| **Shareable params** | Filters/sort that must survive recreate |
| **Opaque client state** | Non-shareable ephemeral UI |
| **Modal / sheet as destination** | Must participate in back stack / deep link |
| **Local overlay** | One-gesture; not addressable |
| **Auth gate** | Block destinations until session ready |
| **Deferred deep link** | Cold start → login → continue to target |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Single stack | Simple mental model | Weak parallel tasks | Need tabs → nest |
| Tabs + stacks | Parallel IA; clear roots | Cross-tab back surprises | Over-nesting; flatten |
| Graph/typed | Safer refactors | Boilerplate | Tiny app → overkill |
| Args identity | Stable deep links | Sensitive/huge values in routes | Selection multi/ephemeral |
| Shareable params | Survive recreate | Ugly/leaky params | High-churn typing → memory |
| Modal-as-destination | Back/deeplink correct | Complexity | Not shareable → local overlay |
| Local overlay | Fast UX | Lost on kill/share | Users need revive → promote |
| Auth gate | Safe default | Bounce loops / flicker | Stabilize session hydrate |
| Deferred deep link | Cold-start continue | Dropped intents if not persisted | Must survive process death → durable intent |

## Behavior under stress

- **Broken back:** filters only in memory → user rage.
  *Mitigate:* promote shareable state to args/params.
- **Deep link into wrong stack:** lands without required parent context.
  *Mitigate:* explicit link → graph mapping; synthesize parents or redirect.
- **Auth bounce loops:** gate races with token hydrate.
  *Mitigate:* single auth boundary; stable redirect target; defer link.
- **Stale arg races:** fast navigation shows wrong entity flash.
  *Mitigate:* key UI by arg; cancel fetches (`networking`).
- **Modal explosion:** un-linkable sheets hide canonical screens.
  *Mitigate:* prefer destinations for shareable flows.
- **Untrusted link open:** open-redirect style abuse / token in query.
  *Mitigate:* allowlist; no secrets in links (`security`).

**Monitor:** deep-link success rate, auth redirect loops, back correctness,
dropped deferred links after kill.

## How to apply

1. List primary journeys → one destination each for shareable steps.
2. Draw shell tree (tabs/stacks vs screens vs overlays).
3. Partition state: route args / shareable params / client memory.
4. Define auth gates and not-found (`error-ux`).
5. Align args with remote-state identity keys.
6. Platform → provider.
7. Decision table.

## Dos and don'ts

**Do**
- Put entity ids in route identity; keep layouts/shells thin.
- Design back and deep link as features, not accidents.
- Align shells with `cn-mobile-screen-composition` islands.

**Don't**
- Don't hide canonical flows behind un-linkable overlays by default.
- Don't put tokens/PII in deep-link query strings.
- Don't mirror the entire global store into navigation state.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Top-level parallel tasks | Tabs vs single stack |
| Destinations sharing chrome | Shell nesting depth |
| Params that must survive kill | Route vs memory |
| Deep-link entry share of sessions | Invest in deferred links / mapping |
| Auth roles | Gate placement |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-screen-composition` — *aligns* shells with feature islands
- `cn-mobile-hybrid-webview` — *registers* WebView destinations / return stacks
- `cn-mobile-client-state` — *receives* non-route ephemeral state
- `cn-mobile-remote-state` / `networking` — *keys off* route identity
- `cn-mobile-app-lifecycle` — *affects* recreate / deferred links
- `cn-mobile-error-ux` — *owns* not-found / deny destination UI
- `cn-mobile-security` — *owns* link trust / open rules

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
