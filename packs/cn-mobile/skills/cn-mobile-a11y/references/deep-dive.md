# Mobile a11y — deep dive

Prefer SKILL.md tables. Notes below are decision-shaped (from distill + platform
practice). Strength: **deep-dive** unless marked default.

## SR smoke script (per critical journey) — default

1. Enable TalkBack or VoiceOver.
2. Complete journey using only SR gestures / focus.
3. Confirm announcements for errors, success, and screen changes.
4. Dismiss modal/sheet and verify focus returns to invoker.
5. Bump system font to largest accessibility size; check clip/overflow on that journey.

Scanner (Accessibility Scanner / Xcode audit) is a **CI floor**, not a ship ceiling.

## Focus ownership across navigation

| Event | Expected focus behavior |
|-------|-------------------------|
| Push destination | Announce screen / move to heading or first meaningful control |
| Present modal/sheet | Contain focus inside; on dismiss return to **invoker** |
| Delete item in list | Refocus a stable neighbor; don't jump to top randomly |
| Virtualized recycle | Stable identity; don't announce recycled cells as new screens |

Modal without focus management is the #1 SR escape hatch into background chrome
(`cn-mobile-navigation` + this skill).

## Labels vs automation traps

- Every interactive control needs an accessible **name** (not only a testID).
- Decorative images: hide from SR; informative images: concise description.
- Don't semantics-spam static text into a wall of announcements.
- "长辈模式"/large-type skin ≠ accessibility: SR, focus, and alternatives still required.

## Lists + virtualization (compose `runtime-perf`)

Virtualization breaks find-in-page and can lie about position unless you expose
collection semantics (set size / position) with **data** indices, not window
indices. Prefer platform list primitives that already expose a11y collection
APIs; custom carousels need explicit work.

## Gesture-only critical actions

If checkout / send / delete is swipe-only, motor and SR users fail. Provide a
visible button (or SR action) path. Reduced-motion: keep state change visible
without relying on animation alone.

## Distill traps (REJECT as product advice)

- Treating AccessibilityService as a product feature for auto-click / automation
  abuse — out of scope; security/platform policy owns abuse.
- Equating Web contentDescription essays with mobile SR journey pass.
