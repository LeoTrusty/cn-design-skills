---
name: cn-delivery-rollback
description: >
  This skill should be used when designing rollback, stop-the-line, forward-fix
  migrations, auto-rollback thresholds, or recovery units after a bad release in
  software delivery / CI/CD / platform design. Use whenever this concern is
  active, even if they do not name `cn-delivery-rollback`.
---

# Rollback and stop-the-line

Define the **rollback unit** and what is **forward-fix only**. Without an
explicit unit, "just roll back" is theater.

## When to / When NOT

**When:** production is in scope; canary/progressive abort; MTTR budgets;
destructive migrations; stop-the-line policy.

**NOT:** rewriting app domain compensation logic here (link backend resilience);
pretending every change is instantly reversible.

## Clarify first

- What fails if this slice is wrong?
- Blast radius of a bad change?
- Who is allowed to stop-the-line / execute rollback in prod?
- **Rollback unit(s):** artifact digest? config revision? traffic weight?
- What is **forward-fix only** (destructive migrations, irreversible data expansion)?
- Auto-rollback on metrics — what confirmation window / hysteresis?

## The options

| Option | Use when |
|--------|----------|
| **Redeploy previous artifact digest** | Immutable images; primary default |
| **Revert config revision** | Config caused the incident; keep same image |
| **Traffic weight / BG cutback** | Progressive or blue-green exposure; fastest stop |
| **Stop-the-line (freeze promotes)** | Ongoing incident; prevent compounding deploys |
| **Forward-fix only path** | Migration cannot reverse — must ship fix forward with runbook |

## Trade-offs

| Option | Solves | Worsens | Change it when… |
|--------|--------|---------|-----------------|
| Image digest rollback | Fast known-good bits | Coupled migrations may break | Schema expand/contract incomplete |
| Config-only revert | Avoids rebuilding | Leaves bad image if image is culprit | Need dual unit checklist |
| Traffic cutback | Seconds-scale MTTR | Sticky bad config/pods remain | Pair with digest/config rollback |
| Auto-rollback on metrics | Removes human lag | **Flappy metrics raise CFR** | Add hysteresis / confirmation window |
| Forward-fix | Honesty about irreversibility | Longer user pain if fix slow | Practice expand/contract earlier |

## Behavior under stress

| Failure | Mitigation ladder |
|---------|-------------------|
| Rollback to vulnerable old version | Pin minimum safe digest; security gate on rollback targets |
| Data expansion not reversible | Declare forward-fix in Clarify; expand/contract migrations |
| Panicked dual deploys | Stop-the-line first; single commander; one rollback unit at a time |
| Auto-rollback flap | Hysteresis, multi-window confirm, human approve on first trip |
| Secret/config rotate failure tied to image rollback | **Decouple** secret promotion from image rollback unless Clarify binds them (`cn-delivery-secrets-config`) |
| Progressive abort without rollback unit | Abort weight **and** declare digest/config action |

## How to apply

1. Clarify ownership, blast radius, and irreversible steps.
2. Name rollback unit(s) + forward-fix list in the design reply.
3. Pick cheapest recovery path that meets `cn-delivery-dora-budget` MTTR.
4. If auto-rollback: write threshold + hysteresis + owner.
5. Decision | Solves | Worsens | Change it when…
6. Stress: vulnerable target, irreversible data, flap, dual deploys.
7. Provider → `references/providers/<x>.md` if named; else generic.

## Dos and don'ts

**Do:** Prefer explicit promotion and rollback units; list forward-fix;
pair traffic kill with a bit/config action.

**Don't:** Equate green CI with prod authz; claim every migration rolls back;
auto-rollback on single noisy sample.

## Numbers that matter

| Signal | Why |
|--------|-----|
| MTTR target | Forces automation vs runbook |
| Auto-rollback confirm window | Flap vs speed |
| Time-to-stop-the-line | Compounding deploy risk |
| % changes marked forward-fix | Honesty of rollback story |

## Choosing a provider

Read `references/providers/<platform>.md` when named; else `generic.md`.

## Related

- `cn-delivery-design` — *orchestrates*
- `cn-delivery-dora-budget` — *sets* MTTR / CFR
- `cn-delivery-progressive-delivery` — *triggers* abort into this skill
- `cn-delivery-secrets-config` — *separates* secret rotate from image rollback
- `cn-delivery-observability` — *attributes* incidents via deploy markers
