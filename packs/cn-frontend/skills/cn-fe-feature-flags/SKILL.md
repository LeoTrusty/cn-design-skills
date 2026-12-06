---
name: cn-fe-feature-flags
description: >
  This skill should be used when the user asks about feature flags, feature
  toggles, gradual rollout, experiments, kill switches, flag lifecycle, or
  OpenFeature-style evaluation. Design flag classes, ownership, and safe
  defaults — never as authorization. Use it whenever this concern is active,
  even if they do not name `cn-fe-feature-flags`.
---

# Feature flags

Flags separate **deploy from launch**, enable experiments, and provide kill
switches. They are lifecycle-managed contracts with owners and expiry — not a
permission system and not permanent hidden branches.

## When to reach for this

- Gradual rollout / dark launch / experiment design.
- Ops kill switch for costly or risky UI.
- Flag governance: owner, expiry, removal.
- Client vs server evaluation placement.

## When NOT to

- Entitlements / plan permissions — use authz/entitlement service
  (`cn-fe-web-security` / backend policy).
- Long-term configuration that is really product settings — typed config.
- Pure A/B visual copy with no metrics plan — still need experiment hygiene.

## Clarify first

- **Flag class?** Release, experiment, ops kill-switch, (avoid permission).
- **Owner + remove-by?** Who deletes the branch?
- **Safe default on provider failure?** Fail open or closed?
- **Where evaluated?** Server/BFF (preferred for security-sensitive) vs client.
- **Metrics / guardrails?** What proves success or triggers kill?
- **Consistency?** Sticky assignment for a journey?

## The options

| Option | Use when |
|--------|----------|
| **Release flag** | Deploy dark; enable gradually; short life |
| **Experiment flag** | Compare variants with declared metric |
| **Ops kill switch** | Rapid disable under incident; reviewed regularly |
| **Server-side evaluation** | Security-sensitive or SEO-critical branching |
| **Client-side evaluation** | UX-only, non-sensitive, offline-tolerant cosmetics |
| **Flag removal workflow** | 100% → delete branch → delete definition |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Release flag | Safer launch | Dual code paths | After 100% + soak → remove |
| Experiment | Learning | Privacy/ethics review; noise | Decision recorded → remove assignment |
| Kill switch | Fast mitigate | Must be drilled; access-controlled | Untested off-path → not a real switch |
| Server eval | Consistent, harder to tamper | Latency/availability dependency | Purely cosmetic client ok |
| Client eval | Fast UX branching | Tamperable; FOUC if late | Security/money → server |
| Removal workflow | Stops flag debt | Requires CI inventory | Overdue flags accumulate → governance fail |

## Behavior under stress

- **Flag as authz:** UI hides button; API still allows.
  *Mitigate:* server entitlement checks; flag only gates rollout.
- **No expiry/owner:** permanent if/else forest.
  *Mitigate:* require owner + remove-by at creation; overdue report.
- **Late client flag → layout swap:** CLS / wrong flash.
  *Mitigate:* evaluate before paint for above-fold; or server bootstrap.
- **Fail-open checkout:** provider down enables risky path.
  *Mitigate:* per-class safe default (checkout fail closed).
- **Untested off path:** kill switch doesn't work.
  *Mitigate:* test both variants; drill kill switch in staging.

**Monitor:** flag age by class, overdue count, evaluation error rate,
time from 100% to code removal, experiment guardrail metrics
(`cn-fe-observability`).

## How to apply

1. Classify flag; forbid permission-as-flag unless entitlement system.
2. Record owner, default, fail behavior, remove-by, metrics.
3. Choose server vs client evaluation.
4. Plan removal ticket with the feature.
5. Decision table.

## Dos and don'ts

**Do:** Owner + expiry; safe defaults; test both sides; remove after rollout.  
**Don't:** Use flags as authz; don't leave release flags forever.

## Numbers that matter

| Quantity | Why |
|----------|-----|
| remove-by date | Debt control |
| Evaluation error rate | Provider health |
| Guardrail metric Δ | Kill / ship decision |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-fe-observability` — *metrics* and release correlation for experiments
- `cn-fe-web-security` — *authz* remains server-side
- `cn-fe-error-ux` — *degrade* UX when flag disables a feature
- `cn-fe-ux-budget` — *guardrail* budgets during rollout

## References

- `references/providers/generic.md`
- `references/deep-dive.md`
- OpenFeature concepts (evaluation API) — governance still required
