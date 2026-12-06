# cn-mobile-offline-sync — provider: rn

RN mapping for durable cache + outbox. OS background limits still apply.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Read-through cache | SQLite / WatermelonDB / MMKV snapshot + age stamp |
| Outbox write queue | Outbox table (SQLite/Watermelon); flush on reconnect |
| Inbox / pull merge | Pull + apply server snapshot; same DB |
| Server-wins / LWW / manual | App policy on merge; not library magic |
| Idempotent mutation | Client `requestId` column; server honors |

## Connectivity + background

| Concern | Prefer |
|---------|--------|
| Online signal | `@react-native-community/netinfo` |
| Flush trigger | Foreground reconnect; coalesce |
| Background | `react-native-background-fetch` / OS BG — **limited**; do not rely for critical flush alone |
| Kill mid-write | Durable outbox before ACK |

## Anti-patterns

- In-memory-only mutation queue for money/edits.
- Blocking entire outbox on one poison row — dead-letter + surface item.

## Fork reminder

Strip Watermelon/SQLite/NetInfo — outbox and conflict options in `SKILL.md` decide.
