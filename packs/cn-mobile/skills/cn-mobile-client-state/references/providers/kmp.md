# cn-mobile-client-state — provider: kmp

Kotlin Multiplatform mapping. Shared **logic**; UI frameworks stay per platform.

## Ladder → shared vs platform

| Generic rung | Typical KMP mapping |
|--------------|---------------------|
| Local widget | Platform UI state (Compose `remember` / SwiftUI `@State`) |
| Lifted parent | Platform parent ownership |
| Route args | Platform nav args; shared models for ids only |
| Scoped feature store | Shared ViewModel / state holder for feature chrome |
| App-wide ephemeral | Shared holder sparingly; avoid dumping DTOs |
| Persisted prefs | `multiplatform-settings` (or expect) for prefs — not entities |

## Shared ViewModel expectations

- Own **selectedId**, wizard step, form draft fields, UI chrome flags.
- Expect Android `ViewModel` / iOS observer binding for lifecycle.
- Do **not** make shared ViewModel the source of truth for remote lists —
  repository + cache owns that (`cn-mobile-remote-state`).

## UI frameworks per platform

Compose Multiplatform / SwiftUI still decide rebuild granularity. Shared holders
expose flows/`StateFlow`; platform collectors colocate churn.

## Fork reminder

Strip KMP/ViewModel names — client vs remote ownership in `SKILL.md` still holds.
