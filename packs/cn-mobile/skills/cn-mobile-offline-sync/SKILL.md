---
name: cn-mobile-offline-sync
description: >
  This skill should be used when the user asks about offline sync, conflict
  resolution, outbox pattern, mobile persistence, offline-first, or write queues
  while offline. Queue, conflict, and sync strategies for intermittently
  connected apps. Use it whenever this concern is active, even if they do not
  name `cn-mobile-offline-sync`.
---

# Offline sync

Queue, conflict, and sync strategies when the network is optional. This block
owns **durable intent** (what the user meant to write) and **merge policy**.
Transport choreography → `cn-mobile-networking`. Freshness of borrowed snapshots
→ `cn-mobile-remote-state`. UI chrome → `cn-mobile-client-state`.

## When to reach for this

- App must read and/or write without connectivity.
- Designing outbox / inbox, retry-after-reconnect, or conflict UX.
- Choosing LWW vs server-wins vs manual merge vs CRDT-class merge.
- Surviving process death mid-upload.

## When NOT to

- Online-only product with "show cached until refresh" — that is remote-state SWR,
  not a sync engine (YAGNI).
- Only asking how to retry/cancel HTTP — `cn-mobile-networking`.
- Only cache ownership / query keys — `cn-mobile-remote-state`.
- Pure empty/offline banner copy — `cn-mobile-error-ux` (compose).

## Clarify first

- **Offline class?** Read-cache only / write-queue / true multi-writer sync?
- **What must never be lost?** Drafts, payments, messages?
- **Conflict domain?** Last-write-wins OK, or user-visible merge?
- **Authority?** Server always wins, or device may diverge then reconcile?
- **Time & clock?** Can you trust device time for LWW?
- **UX while pending?** Optimistic UI, badge counts, blocked actions?

## The options

| Option | Use when |
|--------|----------|
| **Read-through cache only** (default light) | Offline browse of last snapshot; writes require network |
| **Outbox write queue** (default for editable offline) | Durable mutations; flush on reconnect |
| **Inbox / pull snapshot + merge** | Server pushes or pull-replays canonical state |
| **Server-wins** | Conflicts rare; simplicity > local edits |
| **Last-write-wins (LWW)** | Single-field or low-stakes; clocks/versioning agreed |
| **Manual merge UX** | User must choose; high-stakes docs/settings |
| **CRDT / op-based merge** | Collaborative multi-writer; team can own complexity |
| **Idempotent mutation + client request id** | Safe flush retries after kill |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Read cache only | Simple; no conflict | Cannot edit offline | Users must write offline → outbox |
| Outbox | Survives kill; honest pending | Ordering, partial flush, poison messages | Need multi-device merge → stronger policy |
| Server-wins | Predictable authority | Local work discarded | User rage on lost edits → merge UX |
| LWW | Automatic | Silent data loss; clock skew | Conflicts are semantic, not timestamp |
| Manual merge | User control | Slow; design-heavy | Conflicts rare → automate |
| CRDT-class | Concurrent edits | Ops/debug cost; schema rigidity | Domain doesn't need concurrent writers |
| Idempotent writes | Safe retry | Server must honor request id | Money/inventory → require it |

## Behavior under stress

- **Poison message:** one bad payload blocks the queue.
  *Mitigate:* dead-letter + user-visible failed item; don't halt whole outbox.
- **Retry storm on reconnect:** all devices flush at once.
  *Mitigate:* jittered backoff; batch; honor server pressure (`networking`).
- **Silent LWW loss:** two offline edits; one vanishes.
  *Mitigate:* version vectors or manual merge for that entity family.
- **Optimistic lie:** UI committed; server rejects after reconnect.
  *Mitigate:* rollback + `cn-mobile-error-ux`; mark pending vs confirmed.
- **"Offline-first" = read-only HTTP disk cache:** no durable write intent.
  *Mitigate:* name offline **class** (read-cache vs outbox vs multi-writer); don't
  market class-2 as class-3.
- **Partial flush:** half a multi-step transaction applied.
  *Mitigate:* single idempotent intent or compensating actions.
- **Disk full / corruption:** queue unreadable after upgrade.
  *Mitigate:* migration tests; export/fail soft; don't brick launch.

**Monitor:** outbox depth, age of oldest pending, conflict rate, flush failure
class, dead-letter count.

## How to apply

1. Pick **offline class** from Clarify (often: read cache vs outbox).
2. Define entity families and per-family conflict policy (don't one-size).
3. Specify pending/confirmed UX and what survives process death.
4. Align transport retries with outbox (no double POST from UI + queue).
5. Stress poison, reconnect storm, LWW loss, partial flush.
6. Platform → provider.
7. Decision table.

## Dos and don'ts

**Do**
- Treat user intent as durable data with a schema and migration plan.
- Prefer outbox + server authority before inventing CRDTs.
- Make pending vs confirmed visible when stakes are high.

**Don't**
- Don't call "offline-first" a read-only HTTP cache.
- Don't auto-retry non-idempotent payments from a blind loop.
- Don't use device wall-clock alone for high-stakes LWW.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Max offline duration | Cache TTL vs true sync |
| Writers per entity | 1 → outbox+server-wins; many → merge/CRDT |
| Conflict rate | Low → LWW/server-wins; high → manual/CRDT |
| Outbox depth / oldest age | Ops alerts; UX urgency |
| Payload size per mutation | Batching vs per-op flush |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-remote-state` — *pairs with* (snapshot freshness ≠ durable intent)
- `cn-mobile-networking` — *implements* flush transport / backoff
- `cn-mobile-client-state` — *holds* ephemeral draft UI before intent is queued
- `cn-mobile-app-lifecycle` — *triggers* flush on resume / constrains background
- `cn-mobile-error-ux` — *surfaces* pending/failed/conflict
- `cn-mobile-security` — *guards* what may be stored on disk
- `cn-mobile-observability` — *monitors* outbox health

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
