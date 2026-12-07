---
name: cn-delivery-progressive-delivery
description: >
  This skill should be used when designing progressive delivery, canary
  analysis, traffic/weight ramps, deploy-vs-release decoupling, or delivery-plane
  ops kill switches in CI/CD / platform design. Use whenever this concern is
  active, even if they do not name `cn-delivery-progressive-delivery`.
---

# Progressive delivery and ops kill

Progressive delivery **reduces blast radius** and **decouples deployment**
(bits in an environment) from **release** (user exposure). Own traffic/weight
ramps and **ops kill switches** at the delivery plane.

In-app product flag semantics → link `cn-fe-feature-flags` /
`cn-mobile-feature-flags`. This skill does **not** deep-write experiment hash
bucketing or SSR template gray.

## When to / When NOT

**When:** canary/weights/analysis; need abort without full redeploy; ops needs a
fast kill independent of app release trains.

**NOT:** product A/B hypothesis design; authz via flags (flag ≠ authz);
frontend-only gray implementation details.

## Clarify first

- What fails if this slice is wrong?
- Blast radius of a bad change?
- Who may raise/kill traffic weights in prod?
- Which signals are objective (error rate, latency, business success) vs vibes?
- Are delivery-plane kill and in-app flags both in play? Who wins on conflict?

## The options

| Option | Use when |
|--------|----------|
| **All-at-once after gates** | Tiny blast radius already; progressive overhead unjustified |
| **Stepped traffic/weight canary** | Need limited exposure + analysis window |
| **Pre-promotion analysis** | Prove health before any user traffic (or before cut) |
| **Post-promotion analysis** | Watch after each step; abort/advance on thresholds |
| **Delivery-plane ops kill** | Instantly stop promote / drain weight without waiting for app flag train |
| **Compose with in-app flags** | Need user/cohort semantics the mesh cannot express — link FE/mobile |

## Trade-offs

| Option | Solves | Worsens | Change it when… |
|--------|--------|---------|-----------------|
| All-at-once | Simplicity | Full blast on bad change | CFR/MTTR budgets fail |
| Stepped canary | Blast radius; early signal | Pipeline complexity | Missing exit criteria → becomes slow full rollout |
| Analysis gates | Objective advance/abort | Flappy metrics; longer lead time | Need hysteresis → `cn-delivery-rollback` auto-rollback window |
| Ops kill (weights) | Fast stop | Leaves sticky bad config if not rolled | Need image/config rollback unit too |
| Dual planes (mesh + app flags) | Flexible targeting | Two control planes disagree | Write explicit precedence in Clarify |

## Behavior under stress

| Failure | Mitigation ladder |
|---------|-------------------|
| Canary without exit criteria | Add metric + threshold + abort action; else reject design |
| Analysis on vibes | Require SLO-class signals (errors, latency, success) + deploy marker |
| Kill leaves sticky bad config | Pair kill with rollback unit (`cn-delivery-rollback`) |
| Two control planes disagree | Document precedence; single "source of exposure truth" per journey |
| Flag used as authz | Deny; authz stays in identity/policy plane |

**Canary minimum set (default):** (1) traffic/cohort split rule, (2) observation
metrics, (3) **exit criteria** (advance / hold / abort), (4) **auto or one-click
rollback**. Missing (3)/(4) ⇒ treat as incomplete.

## How to apply

1. Clarify blast radius and who may change exposure.
2. State deploy≠release for in-scope journeys.
3. Pick cheapest progressive option that meets `cn-delivery-dora-budget`.
4. Wire analysis signals via `cn-delivery-observability` deploy markers.
5. Write Decision | Solves | Worsens | Change it when…
6. Stress: missing exit criteria, dual planes, sticky config after kill.
7. Provider → `references/providers/<x>.md` if named; else generic.

## Dos and don'ts

**Do:** Decouple deploy from release; require exit criteria; keep delivery kill
separate from product flag semantics (with an explicit link).

**Don't:** Equate green CI with prod authz; deep-write FE hash buckets; pretend
"gradual" without abort.

## Numbers that matter

| Signal | Why |
|--------|-----|
| Initial canary % / step size | Blast per step |
| Analysis window length | Lead time vs confidence |
| Abort threshold (error/latency) | Auto vs manual kill |
| Time-to-kill (ops) | MTTR contribution |

## Choosing a provider

Read `references/providers/<platform>.md` when named; else `generic.md`.
Analysis templates (e.g. progressive controllers) are **mappings**, not new
generic options.

## Related

- `cn-delivery-design` — *orchestrates*
- `cn-delivery-dora-budget` — *sets* numbers
- `cn-delivery-release-strategy` — *chooses* base shape
- `cn-delivery-rollback` — *owns* rollback unit / auto-rollback hysteresis
- `cn-delivery-observability` — *supplies* analysis evidence
- `cn-fe-feature-flags` / `cn-mobile-feature-flags` — *owns* in-app product flags
