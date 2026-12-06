# cn-mobile-remote-state — provider: flutter

Flutter: repository + cache; Riverpod `AsyncNotifier` as observer, not SoT dump.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Fetch-on-mount discard | One-shot Future in screen — rare |
| Normalized remote cache | Repository cache by id + Riverpod/Bloc observers |
| Document / screen cache | Screen-shaped repository methods |
| Realtime mirror | Stream → update repository cache |
| Disk-backed remote cache | drift/isar / files + age; refresh on resume |

## Riverpod / Bloc note

| Pattern | Role |
|---------|------|
| `AsyncNotifier` / `FutureProvider` | Observe repository; expose AsyncValue |
| Cached repository | Owns identity, stale, invalidate |
| Cubit holding GET lists as SoT | **Avoid** — reinvent staleness |

Prefer: repository is SoT for remote; Notifier/Cubit select and present.

## Fork reminder

Strip Riverpod/repository names — cache options in `SKILL.md` still decide.
