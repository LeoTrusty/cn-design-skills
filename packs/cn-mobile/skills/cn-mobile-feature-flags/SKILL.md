---
name: cn-mobile-feature-flags
description: >
  This skill should be used when the user asks about mobile feature flags,
  toggles, gradual rollout, staged release, experiments, kill switches, or flag
  lifecycle. Design flag classes, ownership, and safe defaults — never as
  authorization. Use it whenever this concern is active, even if they do not
  name `cn-mobile-feature-flags`.
---

# Feature flags (mobile)

Flags separate **store submit from launch**, enable experiments, and provide
kill switches. They are lifecycle-managed contracts with owners and expiry —
not a permission system and not permanent hidden branches.

Mirrors `cn-fe-feature-flags`; mobile adds binary lag, offline evaluation, and
store-review constraints.

## When to reach for this

- Gradual / staged rollout / dark launch / experiment design.
- Ops kill switch for costly or risky client paths.
- Flag governance: owner, expiry, removal.
- Remote vs bundled default evaluation (offline-tolerant).

## When NOT to

- Entitlements / plan permissions — use authz/entitlement service
  (`cn-mobile-security` / backend policy).
- Long-term configuration that is really product settings — typed config.
- Pure A/B visual copy with no metrics plan — still need experiment hygiene.

## Clarify first

- **Flag class?** Release, experiment, ops kill-switch, (avoid permission).
- **Owner + remove-by?** Who deletes the branch?
- **Safe default on provider failure / offline?** Fail open or closed?
- **Where evaluated?** Server bootstrap (preferred for security-sensitive) vs client cache.
- **Binary lag?** Old clients may keep old flag code for months.
- **Metrics / guardrails?** What proves success or triggers kill?
- **Consistency?** Sticky assignment for a journey / install?

## The options

| Option | Use when |
|--------|----------|
| **Release flag** | Ship dark; enable gradually; short life |
| **Experiment flag** | Compare variants with declared metric |
| **Ops kill switch** | Rapid disable under incident; reviewed regularly |
| **Server bootstrap + cache** | Security-sensitive or money paths; sticky |
| **Bundled default + remote refresh** | Offline-first; need safe cold start |
| **Store staged rollout** | Platform percentage release (complements flags) |
| **Flag removal workflow** | 100% → delete branch → delete definition |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Release flag | Safer launch | Dual code paths; old binaries linger | After 100% + soak → remove |
| Experiment | Learning | Privacy review; noise | Decision recorded → remove assignment |
| Kill switch | Fast mitigate | Must be drilled; access-controlled | Untested off-path → not a real switch |
| Server bootstrap | Consistent, harder to tamper | Needs network / bootstrap latency | Purely cosmetic client cache ok |
| Bundled default | Offline / cold start safe | Stale defaults until refresh | Money paths → fail closed |
| Store staged | Platform-native percentage | Coarse; slow to stop some stores | Pair with in-app kill for fast stop |
| Removal workflow | Stops flag debt | Requires inventory across app versions | Overdue flags accumulate → governance fail |

## Behavior under stress

- **Flag as authz:** UI hides button; API still allows.
  *Mitigate:* server entitlement checks; flag only gates rollout.
- **No expiry/owner:** permanent if/else forest across app versions.
  *Mitigate:* require owner + remove-by; overdue report includes min supported version.
- **Late remote flag → layout swap:** jank / wrong first paint.
  *Mitigate:* evaluate before first interactive for above-fold; or bootstrap.
- **Fail-open checkout:** provider down enables risky path.
  *Mitigate:* per-class safe default (checkout fail closed).
- **Untested off path:** kill switch doesn't work on old binary.
  *Mitigate:* test both variants; drill kill; keep kill path in supported N versions.
- **Store staged only, no in-app kill:** binary % slow to stop a bad feature.
  *Mitigate:* compose store staged (binary risk) + in-app kill (feature risk);
  see deep-dive.
- **Equating 灰度 / AB / 金丝雀:** wrong owner and metrics.
  *Mitigate:* name flag **class** (release / experiment / ops) before tooling.

**Monitor:** flag age by class, overdue count, evaluation error rate,
time from 100% to code removal, experiment guardrails (`cn-mobile-observability`).

## How to apply

1. Classify flag; forbid permission-as-flag unless entitlement system.
2. Record owner, default, fail/offline behavior, remove-by, metrics.
3. Choose bootstrap vs cached client evaluation.
4. Plan removal ticket with the feature (and min app version).
5. Decision table.

## Dos and don'ts

**Do:** Owner + expiry; safe offline defaults; test both sides; remove after rollout.  
**Don't:** Use flags as authz; don't leave release flags forever across binaries.

## Numbers that matter

| Quantity | Why |
|----------|-----|
| remove-by date | Debt control |
| Evaluation error / stale cache age | Provider health |
| Guardrail metric Δ | Kill / ship decision |
| Min app version still carrying flag | Binary lag |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-observability` — *metrics* and release correlation for experiments
- `cn-mobile-security` — *authz* remains server-side
- `cn-mobile-error-ux` — *degrade* UX when flag disables a feature
- `cn-mobile-ux-budget` — *guardrail* budgets during rollout
- `cn-mobile-app-lifecycle` — *bootstrap* timing on cold start

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
- OpenFeature concepts (evaluation API) — governance still required
