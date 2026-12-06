# cn-mobile-remote-state — deep dive

Vendor-neutral notes. Prefer SKILL.md tables for decisions.

## Boundary with neighboring blocks

| Concern | Owner |
|---------|-------|
| Ownership / freshness / cache shape | **this skill** |
| Retry / cancel / pagination / connectivity pause | `cn-mobile-networking` |
| Outbox / conflict / durable offline | `cn-mobile-offline-sync` |
| UI chrome / drafts / selection | `cn-mobile-client-state` |
| Foreground resume / process death | `cn-mobile-app-lifecycle` |

## Interview-shaped traps

- Dumping all GET JSON into a global Bloc/Redux "so every screen can read it"
  without stale/invalidation semantics.
- One global `staleTime` for flags, profile, and live feed.
- Claiming consistency from a client cache after background kill.
