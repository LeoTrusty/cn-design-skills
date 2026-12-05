# Server state — deep dive

## Definition (decision-grade)

Server state is data whose **authoritative copy** lives on a remote (or otherwise
async) system. The app holds a snapshot, not the source of truth.

Properties that force different tooling than client state:

1. Truth can change without this app knowing.
2. Multiple clients may read/write concurrently.
3. You cannot mutate the canonical value synchronously in memory.

## Interview drills → design answers

| Prompt | Answer that changes design |
|--------|----------------------------|
| Client vs server state? | Ownership + async + silent staleness — not "where the file lives" |
| Why not Redux for API data? | Rebuilding dedupe/stale/retry/GC poorly; use a server-state cache |
| What is staleTime vs gcTime? | Freshness vs memory retention of inactive snapshots |
| When optimistic updates? | When own-write visibility budget < round-trip and rollback is cheap |

## EVAL-ONLY

Memorizing default numbers without a staleness budget, or listing every Query
option, does not belong in design recommendations.
