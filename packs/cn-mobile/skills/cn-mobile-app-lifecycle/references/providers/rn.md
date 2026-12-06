# cn-mobile-app-lifecycle — provider: rn

RN `AppState` + linking. Background execution remains OS-limited.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Ephemeral accept loss | Default; remount clears local state |
| Saved UI state | Persist minimal fields (AsyncStorage/MMKV); nav state optional |
| Disk-backed remote cache | Query/persister or SQLite snapshot + age |
| Durable outbox | Disk queue before ACK (`cn-mobile-offline-sync`) |
| Background task | BG fetch / headless — **best-effort**; not for must-complete alone |
| Deferred deep link / push | Linking + notification payload; persist until auth ready |
| Foreground-only refresh | On `AppState` → `active`: coalesce refetch |

## AppState notes

| Event | Typical action |
|-------|----------------|
| `background` / `inactive` | Flush critical drafts; pause nonessential work |
| `active` | SWR / invalidate stale; resume outbox flush |
| Cold start | Bootstrap flags/session before deferred navigate |

## Fork reminder

Strip AppState/linking names — persist vs accept-loss choices in `SKILL.md` remain.
