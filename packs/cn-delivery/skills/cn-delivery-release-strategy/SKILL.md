---
name: cn-delivery-release-strategy
description: >
  This skill should be used when choosing how bits land in production: rolling,
  recreate, blue-green, canary, or traffic splitting in software delivery /
  CI/CD / platform design. Use whenever this concern is active, even if they do
  not name `cn-delivery-release-strategy`.
---

# Release deployment shape

Choose **how bits land in prod**: rolling, recreate, blue-green, canary.
Pick the **cheapest shape that meets blast-radius and `cn-delivery-dora-budget`** —
not the fanciest demo.

Progressive exposure / analysis windows deepen in
`cn-delivery-progressive-delivery`. Rollback units deepen in
`cn-delivery-rollback`.

## When to / When NOT

**When:** production deploy path is in scope; CFR/MTTR force shape choice;
capacity vs risk trade-off appears.

**NOT:** in-app A/B or product experiment design (link `cn-fe-feature-flags` /
`cn-mobile-feature-flags`); pretending blue-green is default when capacity is
insufficient.

## Clarify first

- What fails if this slice is wrong?
- Blast radius of a bad change?
- Who is allowed to act in prod?
- Peak capacity headroom for a second full stack?
- Sticky sessions / long-lived connections during mixed versions?

## The options

| Option | Use when |
|--------|----------|
| **Recreate** | Downtime acceptable; simplest; tiny internal tools |
| **Rolling** | Default for capacity-tight services; brief mixed versions OK |
| **Blue-green** | Need fast cutover **and** spare capacity for idle env; config must stay homologous |
| **Canary / traffic split** | Need small blast radius + objective analysis window before 100% |

## Trade-offs

| Option | Solves | Worsens | Change it when… |
|--------|--------|---------|-----------------|
| Recreate | Simplicity | Downtime; coarse rollback | Users need continuous availability |
| Rolling | Capacity-friendly continuous deploy | Temporary N/N+1 mesh; sticky-session pain | Mixed-version bugs dominate → BG or canary |
| Blue-green | Fast traffic flip; idle env as rollback target | **~2× capacity**; idle drift if not kept healthy | Cannot fund spare capacity; or idle env diverges |
| Canary | Limits blast radius; early regression signal | Analysis complexity; slow if no exit criteria | Need progressive weights / auto-rollback → also invoke progressive-delivery |

## Behavior under stress

| Failure | Mitigation ladder |
|---------|-------------------|
| Half-upgraded mesh (rolling) | Smaller batches; maxUnavailable discipline; compatibility windows |
| Canary without exit criteria | Define metrics + abort → else it is just slow full rollout |
| Sticky sessions during roll | Drain/connection TTL; session-aware routing; or BG cutover |
| BG "instant rollback" but idle unhealthy | Soak idle; identical config promote; health before cut |
| Capacity shortfall for BG | Do **not** fake BG — use rolling + canary instead |

## How to apply

1. Clarify blast radius, capacity, and mixed-version tolerance.
2. Pick cheapest option that meets `cn-delivery-dora-budget`.
3. If canary/weights/ops kill → compose `cn-delivery-progressive-delivery`.
4. Write Decision | Solves | Worsens | Change it when…
5. Stress: mixed versions, exit criteria, capacity, sticky sessions.
6. Provider → `references/providers/<x>.md` if named; else generic.

## Dos and don'ts

**Do:** Prefer explicit promotion and rollback units; name capacity assumptions
for blue-green.

**Don't:** Equate green CI with prod authz; default to BG without spare capacity;
deep-write app experiment bucketing here.

## Numbers that matter

| Signal | Why |
|--------|-----|
| Spare capacity % for idle stack | Gates BG feasibility |
| MaxUnavailable / surge | Rolling blast during upgrade |
| Canary start % + step schedule | Time-to-full vs risk |
| Mixed-version window length | Compatibility pressure |

## Choosing a provider

Read `references/providers/<platform>.md` when named; else `generic.md`.

## Related

- `cn-delivery-design` — *orchestrates*
- `cn-delivery-dora-budget` — *sets* numbers that force picks
- `cn-delivery-progressive-delivery` — *extends* canary with analysis & kill
- `cn-delivery-rollback` — *defines* rollback unit after shape chosen
