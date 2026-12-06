---
name: cn-fe-view-composition
description: >
  This skill should be used when the user asks about view composition, layout vs
  feature components, design system boundaries, container/presentational split,
  slots, lazy-mount below-fold islands, or premature abstraction in UI structure.
  Compose screens from layouts/features without premature abstraction. Use it
  whenever this concern is active, even if they do not name
  `cn-fe-view-composition`.
---

# View composition

Compose screens from **layouts, features, and primitives** so structure matches
change rates and ownership — without inventing a component taxonomy for its own
sake.

## When to reach for this

- Splitting page shells vs feature modules vs design-system primitives.
- Deciding props/slots vs deep trees; avoiding premature shared components.
- Aligning UI islands with route layouts and error boundaries.

## When NOT to

- Pure state placement — `cn-fe-client-state`.
- Pure URL shell — `cn-fe-routing` (compose *with* it, don't replace it).
- One-off leaf styling with no reuse pressure (YAGNI).

## Clarify first

- **What changes together?** (layout chrome vs feature vs leaf visual)
- **Vertical vs horizontal?** Prefer business-capability slices (orders, billing)
  over technical layers (all forms, all tables) when drawing islands.
- **Reuse count** — 1 screen or N?
- **Team ownership** — who ships this island?
- **Data boundary** — where do fetches/errors stop?
- **Design system** — primitive already exists?

## The options

| Option | Use when |
|--------|----------|
| **Page-local composition** (default) | Single screen; extract later |
| **Layout shell + outlet** | Shared chrome across routes |
| **Feature module island** | Cohesive domain UI + data + errors |
| **Slots / children API** | Parent owns structure; child owns bits |
| **Design-system primitive** | Visual/interaction reused widely, no domain data |
| **Headless behavior + skin** | Behavior reused; visuals vary |
| **Design intake adapter** | Visual Spec from an external design tool; swap tool without new flow |
| **Slice = shippable vertical** | 2–5 screens with UI+logic tasks; independently acceptable |
| **Lazy-mount below-fold island** | Heavy feature/embed not needed for first paint; mount near viewport |
| **i18n-ready composition** | Copy in catalogs; layout survives longer strings / RTL |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Page-local | Fast delivery; no wrong abstraction | Duplication risk | 3rd copy appears with same behavior |
| Layout shell | Consistent chrome | God-layout fetching | Shell starts owning feature data |
| Feature island | Clear ownership; isolatable errors/split | Boundaries to negotiate | Island is one button — overkill |
|Slots | Flexible layout without prop explosion | Indirection | Everything becomes slots → spaghetti |
| DS primitive | Consistency + speed | Wrong domain leaks into DS | Needs product data/API — keep out |
| Headless + skin | Reuse logic across brands | More files/API surface | Only one skin exists |
| Lazy-mount island | Cuts initial JS/fetch for below-fold | Blank until visible; CLS if no reserved box | Island is LCP/critical → mount eagerly; only paint cost → `content-visibility` (`cn-fe-rendering-perf`) |
| i18n-ready composition | Swap locales without rewrite; RTL-safe layout | Catalog discipline; longer copy | Single-locale forever product (rare) |

## Behavior under stress

- **Premature design system:** abstract at copy #1 → awkward API forever.
  *Mitigate:* rule of three; promote with pain evidence.
- **God page:** one file owns fetch, layout, table, modals.
  *Mitigate:* extract feature islands at data/error boundaries.
- **Prop drilling theater:** 8 layers of pass-through.
  *Mitigate:* slots, colocated state, or composition move — not random Context.
- **Cross-feature imports:** circular modules; deploy coupling.
  *Mitigate:* depend inward to primitives; share via explicit APIs.
- **Pixel gate as only done:** visual-diff green while AC/API fail.
  *Mitigate:* behavior evidence first; pixel/L4 optional (`cn-fe-ux-budget`).
- **God design→code dump:** one pass maps entire file to components.
  *Mitigate:* intake → tech align (find references) → slice → implement.
- **Lazy-mount LCP miss:** hero/chat/map deferred incorrectly.
  *Mitigate:* only below-fold non-LCP islands; reserve layout; pair with
  `cn-fe-rendering-perf` visibility ladder.
- **Hardcoded copy / LTR-only CSS:** locale swap breaks layout or ships all languages.
  *Mitigate:* message catalogs (ICU plurals); CSS logical properties; `dir`;
  per-locale chunks; URL locale via `cn-fe-routing`.

**Monitor (design proxies):** files touched per feature PR, import depth,
duplicate UI count, boundary error containment.

## How to apply

1. Sketch screen regions by change rate / ownership.
2. Default page-local; introduce layout shell from routing.
3. Draw feature islands at data + error boundaries.
4. Promote to DS only with ≥3 real call sites and no domain fetch inside.
5. Platform → provider.
6. Decision table.

## Dos and don'ts

**Do**
- Colocate feature UI with its data hooks and empty/error states.
- Prefer duplication briefly over the wrong shared component.
- Align islands with code-split and error-boundary cuts.

**Don't**
- Don't put API calls inside button primitives.
- Don't build a "utils/components" junk drawer.
- Don't force container/presentational dogma when hooks already colocated.
- Don't split "microfrontends" at Button/Form granularity — that is a package, not an island.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Duplicate call sites | Promote vs keep local |
| Teams owning a region | Island boundaries |
| Import depth / prop hops | Slots or state move |
| JS weight of island | Split candidate (`cn-fe-rendering-perf`) |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-fe-routing` — *provides* layout outlets
- `cn-fe-client-state` / `cn-fe-server-state` — *sit inside* islands
- `cn-fe-error-ux` — *boundaries* per island
- `cn-fe-rendering-perf` — *splits* heavy islands
- `cn-fe-scaling-evolution` — *grows* module boundaries with teams

## References

- `references/providers/generic.md`
- `references/providers/react.md`
- `references/deep-dive.md`
