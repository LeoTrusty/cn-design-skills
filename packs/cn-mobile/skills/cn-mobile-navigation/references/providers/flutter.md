# cn-mobile-navigation — provider: flutter

`go_router` / Navigator 2.0 mapping. Generic destination rules still apply.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Single stack | `Navigator` / single `GoRouter` stack |
| Tabs + nested stacks | `StatefulShellRoute` / nested navigators per tab |
| Graph / typed routes | Typed `GoRoute` paths; code-gen optional |
| Path/args identity | Path params (`:id`) |
| Shareable params | Query parameters for filters/sort |
| Opaque client state | Local/`Provider` — not URL |
| Modal as destination | Full-screen dialog route / `parentNavigatorKey` |
| Local overlay | `Overlay` / bottom sheet without route |
| Auth gate | `redirect` on `GoRouter` after session hydrate |
| Deferred deep link | Persist initial URI; redirect after login |

## Deep links

| Concern | Prefer |
|---------|--------|
| Platform | Android App Links / iOS Universal Links + `go_router` |
| Auth bounce | `redirect` with safe return location |

## Fork reminder

Strip go_router names — IA and revive rules in `SKILL.md` still decide.
