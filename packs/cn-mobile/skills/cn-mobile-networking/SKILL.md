---
name: cn-mobile-networking
description: >
  This skill should be used when the user asks about mobile networking, API
  clients, retries, timeouts, backoff, request deduplication, pagination on
  mobile, connectivity changes, BFF / screen aggregation for apps, or HTTP
  choreography. Pick transport patterns and concurrency for app data. Use it
  whenever this concern is active, even if they do not name `cn-mobile-networking`.
---

# Mobile networking

Choose **how** remote snapshots are loaded, deduped, raced, retried,
aggregated, and invalidated over flaky mobile networks. Persistence, conflict,
and offline queues live in `cn-mobile-offline-sync`; this block owns the
**transport choreography** (including BFF shaping).

Mirrors `cn-fe-data-fetching` with radio / background / connectivity deltas.

## When to reach for this

- Timeouts, retries, backoff, idempotency for mobile calls.
- Parallel vs sequential loads; waterfalls; prefetch on intent.
- **BFF / screen aggregation** when the client would fan out many domain APIs.
- Pagination / infinite list loading; abort/race when inputs change.
- Connectivity flips (wifi ↔ cellular ↔ offline) mid-flight.
- H5 and native sharing the same aggregation edge (`cn-mobile-hybrid-webview`).

## When NOT to

- Ownership / freshness / cache-as-SoT — `cn-mobile-remote-state`.
- Conflict resolution / durable offline queue — `cn-mobile-offline-sync`.
- Pure render/virtualization of an already-loaded list — `cn-mobile-runtime-perf`.
- Auth token storage / pinning / JSBridge ACL alone — `cn-mobile-security` /
  `cn-mobile-hybrid-webview` (compose).

## Clarify first

- **Critical path** — which fetches block first interactive?
- **Round-trips** — would a BFF collapse a waterfall under the latency budget?
- **Idempotency** — safe to retry? which methods?
- **Input volatility** — search-as-you-type? rapid screen thrash?
- **Mutation blast radius** — which queries refresh after a write?
- **Background** — must continue when app backgrounds? (`cn-mobile-app-lifecycle`)
- **Failure budget** — show partial UI? queue for later?

## The options

| Option | Use when |
|--------|----------|
| **On-demand fetch** (default) | Observer mounts / key changes; simplest |
| **Prefetch on intent** | Likely navigation; hide latency |
| **Parallel fan-out** | Independent resources on same screen |
| **Sequential / dependent** | Later key needs earlier result |
| **BFF / screen aggregation** | Client would waterfall many domain calls; need shaped DTO + edge auth |
| **Timeout + bounded retry + backoff** | Transient mobile failures; cap attempts |
| **Idempotent write + client request id** | Safe retry on POST-like calls |
| **Pagination / cursor** | Large sets; bounded payload |
| **Cancel in-flight on key change** | Avoid races / stale overwrite |
| **Connectivity-aware pause/resume** | Flaky radio; pair with offline queue |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| On-demand | Simple | Waterfalls if nested | Critical path latency → prefetch/parallel/BFF |
| Prefetch | Feels instant | Wasted bytes / battery | Low hit rate → stop |
| Parallel | Latency ↓ | Server/load spikes | Dependent keys → sequential; or BFF join |
| BFF aggregation | One RTT; client-shaped DTO; edge auth | Extra hop/ops; temptation to stuff business rules | Screen is already 1 call → skip; rules stay in domain services |
| Retry+backoff | Survives blips | Amplifies outages if unbounded | Cap + jitter; honor Retry-After |
| Idempotent writes | Safe retry | Needs server support | Money moves → require request id |
| Cursor pages | Stable, bounded | More round-trips | Tiny lists → single fetch |
| Cancel on change | No stale races | Complexity | Always for search/typeahead |
| Connectivity-aware | Fewer doomed calls | State machine cost | Offline-first product → sync skill |

## Behavior under stress

- **Retry storms:** amplify partial outages.
  *Mitigate:* max attempts, exponential backoff + jitter, circuit/break budget.
- **Stale response wins race:** wrong UI after fast typing/nav.
  *Mitigate:* cancel or ignore outdated generations.
- **No timeout:** hung spinners forever.
  *Mitigate:* per-call timeouts + user-visible retry (`cn-mobile-error-ux`).
- **Waterfall amplify:** screen waits A→B→C on radio.
  *Mitigate:* parallelize independents; **BFF**; defer secondary panels.
- **BFF god-service:** pricing/eligibility copied into BFF per client.
  *Mitigate:* aggregate + shape only; domain services remain authority
  (same rule for native and H5).
- **Background kill mid-upload:** silent data loss.
  *Mitigate:* durable queue (`cn-mobile-offline-sync`) + resume.
- **Large unbounded payloads:** OOM / jank.
  *Mitigate:* pagination; image size policies (`cn-mobile-ux-budget`).

**Monitor:** error rate by endpoint, p95 latency, retry rate, cancel rate,
timeout rate, bytes per journey, critical-path round-trip count.

## How to apply

1. Answer Clarify first; map critical-path fetches and round-trips.
2. Pick transport options (incl. BFF when waterfall misses budget).
3. Define timeout/retry/idempotency knobs.
4. Compose offline-sync when durability needed; hybrid when H5 shares APIs.
5. Platform → providers.
6. Decision table.

## Dos and don'ts

**Do:** Bound retries; cancel races; measure field latency on mid-tier radio;
prefer BFF for shape/aggregate — not domain brain.  
**Don't:** Infinite retry; don't stuff business rules into BFF; don't treat HTTP
200 with error body as success without a contract.

## Numbers that matter

| Quantity | Why |
|----------|-----|
| Round-trips on critical path | Drive parallelize / BFF / prefetch |
| Timeout ms | Hung UX vs false failure |
| Max retries + backoff | Blip survival vs outage amplify |
| p95 latency / error rate | Budget evidence |
| Payload KB per screen | Radio + parse cost |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-remote-state` — *owns* cache freshness / identity (this block transports)
- `cn-mobile-offline-sync` — *durable* queue / conflicts
- `cn-mobile-client-state` — *UI-owned* chrome; not GET entity dumps
- `cn-mobile-hybrid-webview` — *hosts* H5 that should reuse BFF rules
- `cn-mobile-error-ux` — *user-visible* retry / partial UI
- `cn-mobile-security` — *TLS* / auth headers / pinning
- `cn-mobile-ux-budget` — *latency* budgets
- `cn-mobile-app-lifecycle` — *background* networking limits
- `cn-mobile-scaling-evolution` — *when* BFF becomes a platform concern

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
