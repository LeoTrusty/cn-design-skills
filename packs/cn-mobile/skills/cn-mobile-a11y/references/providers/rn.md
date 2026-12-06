# cn-mobile-a11y — provider: rn

React Native accessibility props + `AccessibilityInfo`.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Platform controls first | `Button` / `TextInput` / `Switch` over custom Views |
| Semantic traversal order | Tree order; `accessible` grouping |
| Managed focus | `AccessibilityInfo.setAccessibilityFocus` / move after sheet |
| Names + hints | `accessibilityLabel` / `accessibilityHint` / `accessibilityRole` |
| Live announcements | `AccessibilityInfo.announceForAccessibility` |
| Dynamic Type | Allow font scaling; test large text layouts |
| Reduced motion | Respect OS reduce-motion where you animate |

## Quick checks

| Concern | Prefer |
|---------|--------|
| Icon-only control | Always set `accessibilityLabel` |
| Decorative image | `accessible={false}` / empty label policy |
| Modal | Trap focus conceptually; restore to invoker |
| Lists | Stable keys; announce screen on nav change |

## Fork reminder

Strip accessibilityLabel/`AccessibilityInfo` — platform-first and focus rules in `SKILL.md` remain.
