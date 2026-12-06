---
name: cn-mobile-a11y
description: >
  This skill should be used when the user asks about mobile accessibility, a11y,
  TalkBack, VoiceOver, Dynamic Type, focus order, accessible labels, or
  inclusive mobile interaction. Design inclusive interaction contracts for apps.
  Use it whenever this concern is active, even if they do not name
  `cn-mobile-a11y`.
---

# Mobile accessibility

Treat accessibility as a **first-class interaction contract**: focus order,
accessible names, semantics, large text, and announcements — not a late audit
sticker. Pair with `cn-mobile-error-ux` for error association and
`cn-mobile-runtime-perf` for list virtualization semantics.

Mirrors `cn-fe-a11y` with platform assistive tech (TalkBack / VoiceOver).

## When to reach for this

- Focus order / screen reader traversal / custom controls.
- Labels, hints, traits; form errors and status announcements.
- Dynamic Type / font scaling / hit target sizes.
- Reduced motion and alternative non-gesture paths.

## When NOT to

- Pure visual design-system tokens with no interaction.
- Perf-only list virtualization without a11y — still compose this skill.
- Legal WCAG/ADA certification process (this skill designs; counsel owns compliance claims).

## Clarify first

- **Critical journeys** — completable with TalkBack / VoiceOver only?
- **Custom vs platform** — can a native control suffice?
- **Dynamic content** — how are updates announced?
- **Large text** — layouts reflow at 200% / largest accessibility sizes?
- **Motion / gestures** — honor reduce-motion; provide non-swipe alternatives?

## The options

| Option | Use when |
|--------|----------|
| **Platform controls first** (default) | Buttons, switches, text fields exist |
| **Semantic traversal order** | Focus order matches reading order |
| **Managed focus** | Modals, sheets, navigation changes, delete-then-refocus |
| **Accessible names + hints** | Every control has a name; icons labeled |
| **Live / polite announcements** | Status/errors/async updates must be announced |
| **Dynamic Type / scalable UI** | Text and layout scale without clipping |
| **Reduced-motion / alt paths** | Decorative motion optional; core works without gesture-only |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Platform first | Built-in SR/keyboard semantics | Visual constraints | Design requires composite widget |
| Semantic order | Predictable traversal | Limits fancy visual reorders | Visual ≠ semantic → fix tree |
| Managed focus | Orientation after UI change | Easy to trap/steal focus wrongly | Always restore focus on dismiss |
| Names/hints | SR + automation | Copy discipline | Icon-only need labels |
| Announcements | Async status heard | Noise if overused | Reserve for errors/important status |
| Dynamic Type | Readable for more users | Layout reflow cost | Clip/truncate at large sizes → fail |
| Reduced-motion / alt | Vestibular + motor access | Less flourish | Keep essential state change visible |

## Behavior under stress

- **Unlabeled icon buttons:** SR reads nothing useful.
  *Mitigate:* accessibilityLabel / semantics label on every control.
- **Focus lost on list recycle/nav:** SR jumps randomly.
  *Mitigate:* stable ids; restore focus; announce screen changes.
- **Modal/sheet without focus management:** focus escapes to background.
  *Mitigate:* contain focus; return to invoker on close.
- **Errors only via color/toast:** missed by SR.
  *Mitigate:* text + announce / move focus to first error (`cn-mobile-error-ux`).
- **Gesture-only critical actions:** motor / SR users blocked.
  *Mitigate:* visible button alternative.
- **Automation-only a11y:** scanner green, real SR fails.
  *Mitigate:* scanner as floor + manual TalkBack/VoiceOver smoke on critical journeys.
- **"长辈模式" as a11y done:** large type skin without SR/focus/alt paths.
  *Mitigate:* treat elder mode as one skin; SR journeys remain ship gates.
- **Virtual list lies about position:** window index exposed as collection index.
  *Mitigate:* data-index semantics; prefer platform list a11y; compose
  `cn-mobile-runtime-perf`.

**Monitor:** a11y scanner serious counts, SR journey pass, hit-target misses, large-text clip bugs on ship-critical flows.

## How to apply

1. Critical journeys → TalkBack/VoiceOver script.
2. Prefer platform controls; add focus management at sheets/routes.
3. Label + error association; announce async status.
4. Virtual lists: compose runtime-perf a11y notes.
5. Decision table; weakest point named.

## Dos and don'ts

**Do:** Visible focus; labels before polish; test SR on every sheet/modal; bump largest Dynamic Type on critical journeys.  
**Don't:** Remove focus indicators without replacement; don't semantics-spam static text; don't equate elder/large-type skins with SR pass.

## Numbers that matter

| Quantity | Why |
|----------|-----|
| SR journey pass/fail | Ship gate |
| Scanner serious+ | CI floor (not ceiling) |
| Hit target ≥ ~44–48pt | Touch access |
| Large-text clip bugs | Dynamic Type quality |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-error-ux` — *error* presentation + association
- `cn-mobile-navigation` — *focus* on navigation; deep links
- `cn-mobile-runtime-perf` — *list* virtualization a11y
- `cn-mobile-observability` — optional a11y issue telemetry

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
- Apple Human Interface Guidelines — Accessibility
- Android Accessibility guidelines
