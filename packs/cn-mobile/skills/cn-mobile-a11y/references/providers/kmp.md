# cn-mobile-a11y — provider: kmp

Shared UI is rare; a11y usually lands in **platform UI**.

## Options → APIs

| Generic option | Typical mapping |
|----------------|-----------------|
| Platform controls first | Android View/Compose / iOS UIKit/SwiftUI controls |
| Names + hints | Android `contentDescription`; iOS `accessibilityLabel` / traits |
| Managed focus | Platform focus APIs after nav/sheets |
| Announcements | Platform announce APIs |
| Dynamic Type / Reduce motion | Platform settings observers |

## Share boundary

| Share carefully | Keep platform |
|-----------------|---------------|
| Copy keys, hit-target policy, journey scripts | Actual semantics tree |
| Compose Multiplatform only if product ships shared UI | Expectants for labels when wrapping native |

Do not invent a shared a11y framework; map labels at the UI layer.

## Fork reminder

Strip contentDescription/accessibilityLabel — options in `SKILL.md` remain generic.
