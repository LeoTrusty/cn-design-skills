---
name: cn-delivery-env-promotion
description: >
  This skill should be used when designing environment topology, promotion
  paths, who may promote, ephemeral previews, or stage-to-prod policy in
  software delivery / CI/CD / platform design. Use whenever this concern is
  active, even if they do not name `cn-delivery-env-promotion`.
---

# Environment topology and promotion

Choose the **env graph** and **who/what may promote**. Green CI never implies
production authorization — promotion policy is explicit.

Default production changes follow **declarative desired state + promotion
policy**. Manual cluster patches are a **stress/hotfix path**, not the happy
path (`cn-delivery-iac`).

## When to / When NOT

**When:** multi-env delivery; auto vs manual promote; preview environments;
compliance sign-off placement.

**NOT:** deep service capacity planning (link backend); inventing app feature
scope.

## Clarify first

- What fails if this slice is wrong?
- Blast radius of a bad promote?
- Who is allowed to act in prod (human, bot, break-glass)?
- How prod-like is stage (config homology)?
- Hotfix policy: allowed bypasses and **audit / follow-up merge** rules?

## The options

| Option | Use when |
|--------|----------|
| **Classic N-envs (dev→stage→prod)** | Simple compliance story; few teams |
| **Ephemeral previews + thin long-lived** | High PR throughput; need isolation |
| **Long-lived stage soak** | Need time-based confidence before prod |
| **Prod-like staging (config homology goal)** | Catch drift-sensitive failures |
| **Auto-promote on green gates** | Low blast; strong CRITICAL gates |
| **Signed human/CAB promote** | Regulated or high blast |

## Trade-offs

| Option | Solves | Worsens | Change it when… |
|--------|--------|---------|-----------------|
| More long-lived envs | Catch issues earlier | Cost; **staleness & config drift** | Drift dominates → fewer envs or stronger homology |
| Ephemeral previews | Isolation; parallel review | Cluster cost; flaky provision | Provision time kills lead time |
| Auto-promote | Lead time | Blast if gates weak | CFR rises → add promote-time gates / sign-off |
| Manual/CAB promote | Human judgment | Queue; weekend risk | Evidence shows rubber-stamping → automate gates |

## Behavior under stress

| Failure | Mitigation ladder |
|---------|-------------------|
| stage≠prod config | Homology checklist; same desired-state source; drift detect |
| Broken promote ACL | Least privilege; break-glass with audit; dual control for prod |
| Sticky manual hotfixes bypassing path | Allow break-glass **with audit trail** + mandatory follow-up PR into desired state |
| Clickops as default | Ban as happy path; route via IaC/GitOps promote |
| Auto-promote during incident | Stop-the-line (`cn-delivery-rollback`) overrides auto |

## How to apply

1. Clarify journeys (PR→prod), ACL, and homology expectations.
2. Pick cheapest topology that meets `cn-delivery-dora-budget`.
3. Write promote policy: auto vs signed; bypass audit rules.
4. Decision | Solves | Worsens | Change it when…
5. Stress: drift, ACL, hotfix bypass, incident freeze.
6. Provider → `references/providers/<x>.md` if named; else generic.

## Dos and don'ts

**Do:** Prefer explicit promotion and rollback units; audit hotfixes; keep
desired-state as default path.

**Don't:** Equate green CI with prod authz; leave stage permanently drifted
"because it's only stage".

## Numbers that matter

| Signal | Why |
|--------|-----|
| Promote lead time per env hop | Env wait tax |
| Hotfix bypass count | Path integrity |
| Config drift findings stage↔prod | Homology health |

## Choosing a provider

Read `references/providers/<platform>.md` when named; else `generic.md`.

## Related

- `cn-delivery-design` — *orchestrates*
- `cn-delivery-dora-budget` — *sets* numbers
- `cn-delivery-ci-gates` — *feeds* promote-time assertions
- `cn-delivery-iac` — *owns* desired-state apply path
- `cn-delivery-rollback` — *owns* stop-the-line during incidents
