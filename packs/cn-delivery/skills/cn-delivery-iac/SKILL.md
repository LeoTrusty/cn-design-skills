---
name: cn-delivery-iac
description: >
  This skill should be used when designing infrastructure as code, desired-state
  ownership, drift detection, GitOps apply paths, or clickops bans in software
  delivery / CI/CD / platform design. Use whenever this concern is active, even
  if they do not name `cn-delivery-iac`.
---

# Infrastructure as desired state

Choose **desired-state ownership**, drift detection, and apply path. Production
changes default through **declarative desired state + promotion policy**;
manual patches are stress/hotfix, not the happy path.

Vendor nouns (Terraform/Pulumi/Crossplane/…​) map in providers — options stay
force-shaped.

## When to / When NOT

**When:** env bootstrap; promote path for infra; drift fights; multi-team shared
platform resources.

**NOT:** baking secrets into state as the secret source of truth (link
`cn-delivery-secrets-config`); app service capacity design (link backend).

## Clarify first

- What fails if this slice is wrong?
- Blast radius of a bad apply?
- Who may apply to prod (PR automation vs humans)?
- State backend location, locking, and blast of state loss?
- Bootstrap chicken-egg (how does the first apply happen)?

## The options

| Option | Use when |
|--------|----------|
| **PR-planned desired state (default)** | Auditability; reviewable infra change |
| **Env-folder / app-of-apps layout** | Multi-env promotion of the same intent |
| **Per-service state** | Blast isolation; divergent cadence |
| **Monorepo shared modules** | Strong platform conventions |
| **Continuous reconcile (GitOps)** | Cluster should self-heal toward git |
| **Break-glass clickops** | Incident only — with audit + follow-up PR |

## Trade-offs

| Option | Solves | Worsens | Change it when… |
|--------|--------|---------|-----------------|
| Full IaC + PR | Audit; repeatability | Bootstrap complexity | — |
| Continuous reconcile | Drift resistance | Wrong git = fast wrong | Need stronger promote gates |
| Per-service state | Isolation | Module sprawl | Shared resources need a platform stack |
| Clickops happy path | Speed theater | Undocumented prod | Ban; keep break-glass only |

## Behavior under stress

| Failure | Mitigation ladder |
|---------|-------------------|
| No remote state / no drift detect | **Infrastructure is not credibly repeatable** — add remote state + scheduled drift |
| Drift wars (git vs live) | Reconcile policy; forbid silent live edits; auto-PR drift |
| State lock stuck | Lock TTL; owner runbook; break-glass unlock audited |
| Secrets sprawl in state backends | Encrypt backend; never treat state as secret manager |
| Manual kubectl as default | Route via desired state; hotfix → mandatory follow-up PR (`env-promotion`) |

## How to apply

1. Clarify ownership, state backend, and bootstrap.
2. Pick cheapest desired-state path that meets `cn-delivery-dora-budget` / promote policy.
3. Require drift detection for any "we run IaC" claim.
4. Decision | Solves | Worsens | Change it when…
5. Stress: drift, lock, secret-in-state, clickops.
6. Provider → `references/providers/<x>.md` if named; else generic.

## Dos and don'ts

**Do:** Prefer explicit promotion and rollback units for infra changes; detect
drift; keep break-glass exceptional.

**Don't:** Equate green CI with prod authz; claim repeatability without remote
state + drift; store long-lived secrets only in state files.

## Numbers that matter

| Signal | Why |
|--------|-----|
| Drift findings / week | Happy-path integrity |
| Apply lead time | Infra change tax |
| Break-glass applies / week | Clickops relapse |

## Choosing a provider

Read `references/providers/<platform>.md` when named; else `generic.md`.

## Related

- `cn-delivery-design` — *orchestrates*
- `cn-delivery-env-promotion` — *pairs* promote policy with apply
- `cn-delivery-secrets-config` — *owns* secret source of truth
- `cn-delivery-dora-budget` — *sets* change budgets
