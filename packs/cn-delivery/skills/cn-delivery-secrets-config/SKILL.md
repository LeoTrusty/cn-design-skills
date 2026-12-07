---
name: cn-delivery-secrets-config
description: >
  This skill should be used when designing secrets vs runtime config promotion,
  rotation, injection into workloads, or keeping secrets out of git/images in
  software delivery / CI/CD / platform design. Use whenever this concern is
  active, even if they do not name `cn-delivery-secrets-config`.
---

# Secrets and runtime config promotion

Separate **secret** from **config**. Never bake secrets into images or git.
Cluster-local secret objects alone are not a sufficient **central source of
truth** — prefer a central secret store with inject/short lease/rotation.

## When to / When NOT

**When:** promote paths touch credentials; rotation; stage≠prod config;
CI log leakage risk.

**NOT:** application crypto design; identity provider product selection essays.

## Clarify first

- What fails if this slice is wrong?
- Blast radius of a leaked or stale secret?
- Who may read/rotate prod secrets?
- Are secret rotates **coupled** to image rollback, or **independent**?
  Default: **independent** unless Clarify binds them.
- Config homology expectations across envs?

## The options

| Option | Use when |
|--------|----------|
| **Central secret store + inject** | Default for prod; short lease / rotation |
| **CI-native secret store (pipeline only)** | Build-time creds; still not for runtime sprawl |
| **Sealed/encrypted-in-git envelopes** | GitOps teams needing PR review of secret *refs* |
| **Env-scoped config (non-secret)** | Homologous keys, different values per env |
| **Break-glass copy-paste** | Incident only — audited, rotated after |

**Not an option:** plaintext secrets in git; long-lived secrets only in etcd
without central policy; baking secrets into images.

## Trade-offs

| Option | Solves | Worsens | Change it when… |
|--------|--------|---------|-----------------|
| Central store + inject | Rotation; audit; less sprawl | Platform dependency | — |
| Encrypted-in-git | PR visibility of refs | Key hierarchy ops | Wrong mental model as "git is the vault" |
| Strict promotion of config | Homology | Hotfix speed | Incident needs break-glass + follow-up |
| Bind secret rotate to image rollback | One button | **Coupled failure modes** | Prefer split actions; bind only if Clarify requires |

## Behavior under stress

| Failure | Mitigation ladder |
|---------|-------------------|
| Leaked CI logs | Redaction; short-lived job tokens; secret scanning gates |
| Config drift prod≠stage | Same desired-state keys; promote config separately from code when needed |
| Emergency secret copy-paste | Allow with audit → **rotate** → record follow-up |
| Secret rotate fails mid-incident | Keep secret rollback **independent** of image digest rollback |
| K8s Secret as only truth | Move source of truth to central store; cluster objects become projections |

## How to apply

1. Clarify secret vs config inventory and blast radius.
2. Pick central store + inject unless constraints forbid; document exceptions.
3. Declare whether secret promote/rollback is independent of image rollback.
4. Decision | Solves | Worsens | Change it when…
5. Stress: leak, drift, emergency paste, coupled rollback.
6. Provider → `references/providers/<x>.md` if named; else generic.

## Dos and don'ts

**Do:** Separate secret vs config; rotate after break-glass; prefer short lease;
keep secret actions detachable from image rollback.

**Don't:** Equate green CI with prod authz; commit plaintext secrets; treat
cluster Secret objects as the org vault.

## Numbers that matter

| Signal | Why |
|--------|-----|
| Secret age / rotation SLA | Stale credential risk |
| Break-glass secret events / month | Process health |
| Config drift findings | Homology |

## Choosing a provider

Read `references/providers/<platform>.md` when named; else `generic.md`.

## Related

- `cn-delivery-design` — *orchestrates*
- `cn-delivery-iac` — *pairs* desired state (no secret sprawl in state)
- `cn-delivery-env-promotion` — *applies* config promote policy
- `cn-delivery-rollback` — *coordinates* independent secret vs image actions
- `cn-delivery-ci-gates` — *may* include secret scanning as CRITICAL/WARN
