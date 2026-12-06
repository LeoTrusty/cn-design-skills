# cn-mobile-app-lifecycle — provider: flutter

`WidgetsBindingObserver` / `AppLifecycleListener` mapping.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Ephemeral accept loss | Default widget state |
| Saved UI state | `RestorationMixin` / manual prefs for minimal fields |
| Disk-backed remote cache | Repository disk + age; SWR on resume |
| Durable outbox | drift/isar outbox (`cn-mobile-offline-sync`) |
| Background task | `workmanager` — limited; disk outbox is source of truth |
| Deferred deep link / push | Initial route / notification → persist intent |
| Foreground-only refresh | On `AppLifecycleState.resumed`: coalesce refetch |

## Lifecycle hooks

| State | Typical action |
|-------|----------------|
| `paused` / `inactive` | Persist drafts; cancel noncritical timers |
| `resumed` | Refresh stale remote; flush outbox |
| `detached` | Treat as process end — durable state only |

## Fork reminder

Strip WidgetsBindingObserver names — lifetime options in `SKILL.md` still decide.
