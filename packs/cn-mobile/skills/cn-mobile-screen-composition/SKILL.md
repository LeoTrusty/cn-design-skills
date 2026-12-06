---
name: cn-mobile-screen-composition
description: >
  This skill should be used when the user asks about mobile screen composition,
  feature modules, layout shells vs screens, design-system boundaries, slots,
  lazy-mount heavy screens/widgets, or premature UI abstraction on mobile.
  Compose screens from shells/features without premature abstraction. Use it
  whenever this concern is active, even if they do not name
  `cn-mobile-screen-composition`.
---

# Mobile screen composition

Compose screens from **shells, feature modules, and primitives** so structure
matches change rates and ownership — without inventing a component taxonomy for
its own sake.

Mirrors `cn-fe-view-composition` with navigation-shell / tab / modal deltas.

## When to reach for this

- Splitting app shells (tab/drawer chrome) vs feature modules vs design-system primitives.
- Deciding props/slots vs deep trees; avoiding premature shared widgets.
- Aligning feature islands with navigation graphs and error boundaries.

## When NOT to

- Pure state placement — `cn-mobile-client-state` / `cn-mobile-remote-state`.
- Pure nav graph / deep links — `cn-mobile-navigation` (compose *with* it).
- One-off leaf styling with no reuse pressure (YAGNI).

## Clarify first

- **What changes together?** (chrome vs feature vs leaf visual)
- **Vertical vs horizontal?** Prefer business-capability slices over technical layers.
- **Reuse count** — 1 screen or N?
- **Team ownership** — who ships this module?
- **Data boundary** — where do fetches/errors stop?
- **Design system** — primitive already exists?

## The options

| Option | Use when |
|--------|----------|
| **Screen-local composition** (default) | Single screen; extract later |
| **Shell + outlet** (tab/stack chrome) | Shared chrome across destinations |
| **Feature module island** | Cohesive domain UI + data + errors |
| **Slots / children API** | Parent owns structure; child owns bits |
| **Design-system primitive** | Visual/interaction reused widely, no domain data |
| **Headless behavior + skin** | Behavior reused; visuals vary (multi-brand) |
| **Lazy-mount heavy widget** | Maps/video/charts not needed for first paint |
| **i18n-ready composition** | Copy in catalogs; layout survives longer strings / RTL |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Screen-local | Fast delivery; no wrong abstraction | Duplication risk | 3rd copy appears with same behavior |
| Shell + outlet | Consistent chrome | God-shell fetching | Shell starts owning feature data |
| Feature island | Clear ownership; isolatable errors/split | Boundaries to negotiate | Island is one button — overkill |
| Slots | Flexible layout without prop explosion | Indirection | Everything becomes slots → spaghetti |
| DS primitive | Consistency + speed | Wrong domain leaks into DS | Needs product data/API — keep out |
| Lazy-mount | Cuts cold work / binary paths | Blank until visible | Widget is LCP/critical → mount eagerly |
| i18n-ready | Locale/RTL-safe layout | Catalog discipline | Single-locale forever product (rare) |

## Behavior under stress

- **Premature design system:** abstract at copy #1 → awkward API forever.
  *Mitigate:* rule of three; promote with pain evidence.
- **God screen:** one file owns fetch, list, modals, permissions.
  *Mitigate:* extract feature islands at data/error boundaries.
- **Shell owns feature fetch:** tab/drawer chrome loads domain APIs.
  *Mitigate:* shell stays chrome + outlet; islands own data/errors
  (`cn-mobile-remote-state`, `cn-mobile-error-ux`).
- **Prop drilling theater:** many layers of pass-through.
  *Mitigate:* slots, colocated state, or composition move — not random Context.
- **Cross-feature imports:** circular modules; deploy coupling.
  *Mitigate:* depend inward to primitives; share via explicit APIs.
- **组件化 at Button granularity:** "micro-apps" that are really shared widgets.
  *Mitigate:* package/DS for primitives; islands follow business change rates
  (see deep-dive; climb modules via `cn-mobile-scaling-evolution`).
- **Lazy-mount critical miss:** hero/map deferred incorrectly.
  *Mitigate:* only non-critical heavy widgets; reserve layout; pair
  `cn-mobile-runtime-perf`.

**Monitor (design proxies):** files touched per feature PR, import depth,
duplicate UI count, boundary error containment.

## How to apply

1. Sketch screen regions by change rate / ownership.
2. Default screen-local; introduce shell from navigation.
3. Draw feature islands at data + error boundaries.
4. Promote to DS only with ≥3 real call sites and no domain fetch inside.
5. Platform → provider.
6. Decision table.

## Dos and don'ts

**Do**
- Colocate feature UI with its data hooks and empty/error states.
- Prefer duplication briefly over the wrong shared widget.
- Align islands with navigation destinations and error boundaries.

**Don't**
- Don't put API calls inside button primitives.
- Don't build a "utils/widgets" junk drawer.
- Don't split "micro-apps" at Button/Form granularity — that is a package, not an island.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Duplicate call sites | Promote vs keep local |
| Teams owning a region | Island boundaries |
| Import depth / prop hops | Slots or state move |
| Cost of heavy widget | Lazy-mount / deferred init candidate |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-navigation` — *provides* shells / destinations
- `cn-mobile-hybrid-webview` — *places* hybrid islands vs native islands
- `cn-mobile-client-state` / `cn-mobile-remote-state` — *sit inside* islands
- `cn-mobile-error-ux` — *boundaries* per island
- `cn-mobile-runtime-perf` — *defers* heavy widgets
- `cn-mobile-scaling-evolution` — *grows* module boundaries with teams

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
