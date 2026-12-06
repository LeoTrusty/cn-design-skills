# cn-mobile-offline-sync — deep dive

Prefer SKILL.md tables. Extra notes for interview-shaped traps.

## Offline class ladder

1. **Online-only** — spinner when offline; no durable writes.
2. **Read-through cache** — browse last snapshot; writes blocked or queued as *errors*.
3. **Outbox** — durable mutations; flush on reconnect; pending UX.
4. **Multi-writer sync** — conflict policy required (server-wins / LWW / manual / CRDT).

Climb only with product force. "Offline-first" marketing without a class is a smell.

## Outbox vs remote cache

| Concern | Owner |
|---------|-------|
| Borrowed GET snapshot freshness | `cn-mobile-remote-state` |
| User write intent durability | **this skill** |
| HTTP retry/cancel | `cn-mobile-networking` |

## Common interview answers that fail fork test

- "Just use Realm/SQLite" — storage ≠ conflict policy.
- "LWW always" — silent loss on concurrent edits.
- "CRDT for everything" — ops cost without concurrent writers.
