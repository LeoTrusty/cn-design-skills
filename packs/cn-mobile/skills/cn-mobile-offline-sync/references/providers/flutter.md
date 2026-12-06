# cn-mobile-offline-sync — provider: flutter

Flutter mapping: drift/isar + outbox; Workmanager is best-effort.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Read-through cache | `drift` / `isar` / Hive snapshot + age |
| Outbox write queue | Outbox table; flush on reconnect |
| Inbox / pull merge | Same store; apply server snapshot |
| Conflict policy | App-level (server-wins / LWW / merge UX) |
| Idempotent mutation | Persist client request id with row |

## Connectivity + background

| Concern | Prefer |
|---------|--------|
| Online signal | `connectivity_plus` |
| Flush trigger | App resume + connectivity regain |
| Background | `workmanager` — OEM-limited; critical writes must survive via disk outbox |
| Isolate flush | Heavy merge off UI isolate when needed |

## Anti-patterns

- Optimistic UI without durable outbox for must-not-lose writes.
- Assuming Workmanager guarantees timely delivery.

## Fork reminder

Strip drift/Workmanager names — sync options in `SKILL.md` still hold.
