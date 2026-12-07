---
name: cn-delivery-ci-gates
description: >
  This skill should be used when the user asks about CI gates, required checks,
  quality gates, policy-as-code, artifact provenance, or merge/promote blockers
  in software delivery / CI/CD / platform design. Use whenever this concern is
  active, even if they do not name `cn-delivery-ci-gates`.
---

# CI quality and policy gates

Choose **what must be true** before merge or environment promotion. A gate is
an assertion with an exit code — "look at a dashboard" is not a gate.

## When to / When NOT

**When:** designing pipelines; CFR/lead-time tension; policy/compliance hooks;
speeding review while keeping safety.

**NOT:** inventing app domain business rules inside CI; equating green CI with
production authorization (`cn-delivery-env-promotion` owns who may promote).

## Clarify first

- What fails if a bad change slips past this gate?
- Blast radius of a bad merge vs bad promote?
- Who may bypass, and is bypass audited?
- Which suites are **CRITICAL** (fail-closed) vs **WARN** (advisory)?

## The options

| Option | Use when |
|--------|----------|
| **Advisory / WARN only** | Early signal; must not block frequency yet |
| **Required status checks (merge)** | Default for mainline; pinned to protected branch |
| **Promote-time gates** | Extra assertions before stage→prod (policy, soak, sign-off) |
| **Signed artifact / provenance** | Supply-chain or regulated promote |
| **SBOM / license / vuln policy-as-code** | Org mandates; keep CRITICAL vs WARN explicit |
| **Progressive required suites** | Climb strictness as CFR evidence allows |

## Trade-offs

| Option | Solves | Worsens | Change it when… |
|--------|--------|---------|-----------------|
| WARN-only | Keeps deploy frequency | False safety theater | CFR rising or incidents show ignored warnings |
| Required merge checks | Stops known-bad SHA | Lead time; flake tax | Flake storm → quarantine before adding more required |
| Promote-time gates | Separates "mergeable" from "releasable" | Dual gate drift | Same checks duplicated without owner |
| Provenance / signing | Tamper evidence | Bootstrap & key ops cost | Compliance or multi-team artifact trust requires it |
| Aggressive required suites | Lower CFR | Kills frequency under flake | Measure flake rate; shrink CRITICAL set |

## Behavior under stress

| Failure | Mitigation ladder (weak → strong) |
|---------|-----------------------------------|
| Flake storm | Quarantine flaky tests → retry with budget → demote to WARN → fix ownership |
| Bypassed protected branch | Remove blanket admins; require dual control; audit bypasses |
| Green on wrong SHA | Require checks on **the exact commit** being promoted; block re-tag tricks |
| Speeding merge, rising rollbacks | Keep **rollback rate / incident rate** as guardrails (`cn-delivery-dora-budget`); slow the process if guardrails trip |
| "We looked at the chart" as a gate | Replace with CRITICAL assertion + non-zero exit; WARN for soft signals |

## How to apply

1. Clarify blast radius and who may bypass.
2. Split every check into **CRITICAL (fail-closed, blocks promote/merge)** vs
   **WARN (alert only)**. Looking at a report ≠ gate.
3. Pin required checks to the **correct SHA** and protected branch policy.
4. Pick the cheapest CRITICAL set that meets `cn-delivery-dora-budget`.
5. Write Decision | Solves | Worsens | Change it when…
6. Stress: flake, bypass, wrong SHA, rollback-rate guardrail.
7. Provider → `references/providers/<x>.md` if named; else generic.

## Dos and don'ts

**Do:** Fail-closed on CRITICAL; quarantine flakes before widening required sets;
treat rollback/incident rate as guardrails when accelerating review.

**Don't:** Equate green CI with prod authz; deep-write app domain logic here;
silently promote WARN to CRITICAL without CFR evidence.

## Numbers that matter

| Signal | Why |
|--------|-----|
| Flake rate of required suites | Predicts false lead-time tax |
| Bypass count / week | Undermines every gate |
| CFR vs gate strictness | Validates CRITICAL set |
| Rollback rate after review speedups | Guardrail for "faster merge" |

## Choosing a provider

Read `references/providers/<platform>.md` when a CI vendor is named; otherwise
`generic.md`. Fork test: vendor nouns must not change the CRITICAL/WARN options.

## Related

- `cn-delivery-design` — *orchestrates*
- `cn-delivery-dora-budget` — *sets* numbers / guardrails
- `cn-delivery-env-promotion` — *applies* promote-time ACL
- `cn-delivery-rollback` — *consumes* stop-the-line when gates missed in prod
