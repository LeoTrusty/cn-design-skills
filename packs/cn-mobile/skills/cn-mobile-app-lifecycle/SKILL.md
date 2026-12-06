---
name: cn-mobile-app-lifecycle
description: >
  This skill should be used when the user asks about app lifecycle, background
  fetch, process death, saved state, foreground resume, or task continuity.
  Background/foreground, process death, and task continuity. Use it whenever this
  concern is active, even if they do not name `cn-mobile-app-lifecycle`.
---

# App lifecycle

Design for **interrupted execution**: backgrounding, OS kills, warm resume, and
what must continue or restore. Cold-start budgets pair with
`cn-mobile-runtime-perf`; durable writes pair with `cn-mobile-offline-sync`.

## When to reach for this

- Deciding what survives process death vs warm resume.
- Background upload/sync, push-driven wake, scheduled work.
- Restoring navigation / drafts / remote cache after kill.
- Launch paths: cold / warm / deep-link / notification.

## When NOT to

- Pure frame jank with process always foreground — `runtime-perf`.
- Cache freshness policy alone — `remote-state` (compose resume refetch here).
- Online-only screen with no restore needs (YAGNI).

## Clarify first

- **Activation class?** Cold launch (new process) vs warm vs hot/resume — budgets differ.
- **What user-visible failure** if killed mid-flow?
- **Must continue in background?** Upload, location, audio?
- **Restore bar?** Exact UI, last destination, or fresh home?
- **Data classes:** ephemeral UI / remote snapshot / durable outbox?
- **Cold shell?** Disk dehydrate for TTID vs wait for network (`remote-state`, `runtime-perf`)?
- **OS limits?** Background execution budget; OEM kills.

## The options

| Option | Use when |
|--------|----------|
| **Ephemeral — accept loss** (default light) | Low-stakes UI; recreate cheap |
| **Saved UI state** | Forms/scroll/nav that must return after kill |
| **Disk-backed remote cache + age** | Cold **TTID** shell; SWR on resume (not offline outbox) |
| **Durable outbox** | Writes must not vanish mid-upload |
| **Background task / worker** | Work must progress while backgrounded (within OS rules) |
| **Deferred deep link / notification intent** | Continue journey after cold start + auth |
| **Foreground-only refresh** | Resume triggers coalesced refetch; no background sync |
| **Stage resume work** | Avoid every screen refetching at once after foreground |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Accept loss | Simple | User rework | Drafts/payments matter → persist |
| Saved UI state | Continuity | Migration; stale restore | State huge/sensitive → narrow fields |
| Disk remote cache | Fast cold TTID shell | Stale-on-disk risk | Must be fresh → tighten age + resume SWR |
| Outbox | No silent write loss | Queue complexity | Online-only → drop |
| Background worker | Progress offline/BG | OEM kills; battery/review | Work can wait for foreground |
| Deferred intent | Marketing/push continue | Dropped if not persisted | High drop rate → durable intent store |
| Foreground refresh | Simple freshness | No BG updates | Need push/realtime → escalate |
| Stage resume work | Stops resume storms | Needs coalesce policy | Pair remote-state staleTime |

## Behavior under stress

- **Kill mid-upload:** user thinks send succeeded.
  *Mitigate:* outbox + confirmed vs pending UX (`offline-sync`, `error-ux`).
- **Resume refetch storm:** every screen refetches at once.
  *Mitigate:* remote-state staleTime + coalesce; budget critical paths.
- **Background promise theater:** claim "upload continues forever" against OEM kills.
  *Mitigate:* durable outbox + resume flush; never promise OS-violating BG.
- **Stale disk lie:** old cache shown as truth after long kill.
  *Mitigate:* age stamp; banner if beyond policy; force refresh.
- **Background denial:** OEM kills workers silently.
  *Mitigate:* don't promise BG; flush on resume; user-visible pending.
- **Notification open race:** intent lost during splash/auth.
  *Mitigate:* durable deferred link until routed.
- **Saved state too big:** slow restore / crash loops.
  *Mitigate:* persist minimal ids; rehydrate entities from cache/network.

**Monitor:** cold vs warm start rates, kill-during-pending rate, deferred-link
drop rate, resume refresh volume, BG task failure class.

## How to apply

1. Classify data: ephemeral / remote snapshot / durable intent.
2. Pick restore + background options per class (table).
3. Align with navigation (deferred links) and remote-state (resume SWR).
4. Stress kill mid-write, resume storms, stale disk.
5. Platform → provider (BG APIs differ sharply).
6. Decision table.

## Dos and don'ts

**Do**
- Assume process death is normal on mobile.
- Persist **intent**, not whole object graphs, when possible.
- Make pending/confirmed visible for BG-sensitive actions.

**Don't**
- Don't treat "onPause save everything" as a sync strategy.
- Don't promise background work the OS won't allow.
- Don't restore secrets into plaintext prefs (`security`).

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Kill rate mid-pending | Forces outbox |
| Time backgrounded before resume | Stale age / SWR policy |
| Restore payload size | Minimal saved state |
| BG execution window | Worker vs resume-only |
| Deferred-link drop % | Durable intent store |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-offline-sync` — *owns* durable write queue
- `cn-mobile-remote-state` — *owns* snapshot freshness on resume
- `cn-mobile-runtime-perf` — *owns* cold-start work budget
- `cn-mobile-navigation` — *owns* deferred destination routing
- `cn-mobile-networking` — *implements* resume flush/refetch transport
- `cn-mobile-error-ux` — *surfaces* interrupted / pending states
- `cn-mobile-observability` — *measures* launch/kill/resume health

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
