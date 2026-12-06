# cn-mobile-remote-state — provider: kmp

Shared repository + cache; disk via SQLDelight / multiplatform-settings.

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Fetch-on-mount discard | Rare one-shot use-case |
| Normalized remote cache | Shared in-memory cache by entity id |
| Document / screen cache | Screen DTOs when reuse is rare |
| Realtime mirror | Shared socket handler → cache updates |
| Disk-backed remote cache | SQLDelight / settings + **age stamp**; SWR on foreground |

## Boundary

| Share | Platform |
|-------|----------|
| Repository API, keys, stale policy, mappers | UI collectors (Compose/SwiftUI) |
| Disk schema + migrations | Exact file paths / Keychain for tokens only |

UI frameworks observe flows; they do not own remote truth.

## Fork reminder

Strip SQLDelight/Flow names — staleTime/invalidation ideas in `SKILL.md` remain.
