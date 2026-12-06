---
name: cn-fe-a11y
description: >
  This skill should be used when the user asks about accessibility, a11y, WCAG,
  keyboard navigation, focus management, ARIA, screen readers, accessible forms,
  or live regions. Design inclusive interaction contracts for UI. Use it whenever
  this concern is active, even if they do not name `cn-fe-a11y`.
---

# Accessibility

Treat accessibility as a **first-class interaction contract**: keyboard operability,
visible focus, accessible names, semantics, and announcements — not a late audit
sticker. Pair with `cn-fe-error-ux` for error association and `cn-fe-rendering-perf`
for virtualized list semantics.

## When to reach for this

- Keyboard / focus order / skip links / modals.
- Form labels, error association, live regions.
- Custom widgets needing ARIA.
- Reduced-motion and progressive enhancement expectations.

## When NOT to

- Pure visual design-system tokens with no interaction — `cn-fe-view-composition`.
- Perf-only virtualization without a11y — still compose this skill.
- Legal WCAG certification process (this skill designs; counsel owns compliance claims).

## Clarify first

- **Critical journeys** — can they be completed keyboard-only?
- **Custom vs native** — can a native control suffice?
- **Dynamic content** — how are updates announced?
- **Locales / RTL** — focus order and reading direction (`cn-fe-routing` / view).
- **Motion** — honor `prefers-reduced-motion` (`cn-fe-rendering-perf`).

## The options

| Option | Use when |
|--------|----------|
| **Native controls first** (default) | Buttons, links, inputs exist |
| **DOM focus order** | Tab order matches visual reading order |
| **Managed focus** | Modals, drawers, route changes, delete-then-refocus |
| **Accessible names + labels** | Every control has a name; inputs have labels |
| **Live regions** | Status/errors/async updates must be announced |
| **ARIA patterns (sparingly)** | Custom composite widgets after native fails |
| **Reduced-motion / PE** | Decorative motion optional; core works without |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Native first | Built-in keyboard/semantics | Visual constraints | Design requires composite widget |
| DOM order | Predictable tabbing | Limits fancy visual reorders | Visual order ≠ DOM → reorder DOM or use care |
| Managed focus | Orientation after UI change | Easy to trap/steal focus wrongly | Always restore focus on close |
| Names/labels | SR + automation | Copy discipline | Icon-only buttons need aria-label |
| Live regions | Announces async status | Noise if overused | Reserve for errors/important status |
| ARIA patterns | Complex widgets possible | Easy to get wrong | Prefer native; test with SR |
| Reduced-motion | Vestibular safety | Less flourish | Keep essential state change visible |

## Behavior under stress

- **Positive tabindex soup:** `tabindex="1..n"` fights DOM order.
  *Mitigate:* use `0` / `-1` only; reorder DOM.
- **Focus lost on virtualize/rerender:** SR jumps randomly.
  *Mitigate:* stable ids; restore focus; data-index `aria-posinset`.
- **Modal without trap/restore:** focus escapes to background.
  *Mitigate:* inert background; return focus to invoker on close.
- **Errors only via color/toast:** missed by SR/keyboard.
  *Mitigate:* text + `aria-describedby` / focus move to first error.
- **Automation-only a11y:** axe green, real SR fails.
  *Mitigate:* axe as gate + manual keyboard/SR smoke on critical journeys.

**Monitor:** axe serious/critical counts, keyboard journey pass, focus-visible present,
SR smoke on ship-critical flows.

## How to apply

1. Critical journeys → keyboard script.
2. Prefer native; add focus management at overlays/routes.
3. Label + error association; live region for async status.
4. Virtual lists/feeds: compose rendering-perf a11y notes.
5. Decision table; weakest point named.

## Dos and don'ts

**Do:** Visible `:focus-visible`; labels before polish; test keyboard on every overlay.  
**Don't:** Remove focus outlines without replacement; don't ARIA-spam static text.

## Numbers that matter

| Quantity | Why |
|----------|-----|
| Keyboard journey pass/fail | Ship gate |
| Axe serious+ | CI floor (not ceiling) |
| Focus restore misses | Overlay quality |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-fe-error-ux` — *error* presentation + association
- `cn-fe-view-composition` — *structure* / DS primitives
- `cn-fe-rendering-perf` — *virtualization* a11y
- `cn-fe-routing` — *focus* on navigation; locale/RTL
- `cn-fe-observability` — optional a11y issue telemetry

## References

- `references/providers/generic.md`
- `references/deep-dive.md`
- [web.dev — Learn Accessibility / Focus](https://web.dev/learn/accessibility/focus)
- WAI-ARIA APG patterns
