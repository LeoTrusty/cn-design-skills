---
name: cn-mobile-observability
description: >
  This skill should be used when the user asks about mobile observability, crash
  reporting, ANR, freeze detection, release identity, client telemetry, RUM for
  apps, or post-release alerts. Design how the app proves health after ship. Use
  it whenever this concern is active, even if they do not name
  `cn-mobile-observability`.
---

# Mobile observability

Make production **evidence-bearing**: crashes/ANR with release identity, journey
signals, startup/perf field data, and alerts with owners. A green store submit
only proves the binary was accepted — not that users are healthy.

Budgets live in `cn-mobile-ux-budget`; this block owns **measurement, correlation,
and operational response**. Mirrors `cn-fe-observability` with mobile signals.

## When to reach for this

- Crash / ANR / freeze monitoring and symbolication.
- Release tagging, staged rollout metrics, post-release alerts.
- Startup / frame / network field telemetry.
- Privacy/sampling for client telemetry.

## When NOT to

- Setting cold-start/FPS numbers themselves — `cn-mobile-ux-budget`.
- Feature rollout mechanics — `cn-mobile-feature-flags`.
- Backend APM-only with no client surface (still pair for traces).

## Clarify first

- **Which journeys** must prove healthy after release?
- **Crash vs ANR vs non-fatal** — which gate ship / rollback?
- **Release identity** — version + build + commit/digest on every event?
- **Symbolication** — dSYM / mapping upload private and automated?
- **PII / sampling** — what must never leave the device?
- **Alert owner** — who pages when crash rate regresses?

## The options

| Option | Use when |
|--------|----------|
| **Crash + ANR monitoring** (default) | Need actionable stacks in production |
| **Release-correlated telemetry** | Prove "errors rose after this build" |
| **Startup / perf field metrics** | Cold start, frame drops by journey |
| **Journey / product markers** | Funnel success + technical failure together |
| **Breadcrumbs / session replay (careful)** | Reproduce rare crashes; privacy review |
| **Privacy-minimized sampling** | High volume or regulated data |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Crash + ANR | User-killing bugs visible | Needs symbols + noise triage | Non-fatals flood → rate-limit / group |
| Release correlation | Fast bisect / rollback | Discipline to stamp every build | Multi-flavor builds → stamp per artifact |
| Startup/perf field | Real-device truth | Volume/cost; device cardinality | Tiny internal tool → lab may suffice |
| Journey markers | Ties UX to business | Cardinality if unbounded screens | High-card labels → bucket routes |
| Session replay | Rich repro | Privacy/storage risk | Default off; sample + redact |
| Sampling | Cost + privacy | Miss rare bugs | Critical paths → higher sample / always-on crashes |

## Behavior under stress

- **Logcat ≠ observability:** users leave; you never see it.
  *Mitigate:* structured events to a telemetry backend.
- **No release id:** "crash up" cannot map to a build.
  *Mitigate:* stamp version/build/SHA on app + SDK.
- **Missing symbols:** stacks useless.
  *Mitigate:* CI upload dSYM/ProGuard/R8 maps; keep private.
- **High-cardinality metrics:** raw screen ids / user ids explode series.
  *Mitigate:* route templates; bounded error kinds.
- **Alert without owner/runbook:** pages nobody.
  *Mitigate:* threshold + owner + staged rollback / kill-switch (`cn-mobile-feature-flags`).

**Monitor:** crash-free users %, ANR rate by release, cold-start p75, critical-journey success, alert MTTA.

## How to apply

1. List critical journeys + budgets (`cn-mobile-ux-budget`).
2. Choose crash/ANR + release stamp; automate symbol upload.
3. Define alert thresholds and owners; link rollback path.
4. Privacy/sampling review.
5. Platform → providers.
6. Decision table.

## Dos and don'ts

**Do:** Stamp releases; keep maps private; alert with owners; prefer crash-free % over raw counts.  
**Don't:** Ship without symbolication; don't log tokens/PII; don't treat console as prod telemetry.

## Numbers that matter

| Quantity | Why |
|----------|-----|
| Crash-free users % | Ship / rollback gate |
| ANR rate Δ vs previous release | Android health |
| Cold-start p75 by journey | Budget evidence |
| Sample rate | Cost vs coverage |
| Symbolicate success | Actionability |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-ux-budget` — *sets* targets this skill measures
- `cn-mobile-feature-flags` — *links* kill-switch / experiment metrics
- `cn-mobile-error-ux` — *user-visible* recovery; this skill *ops-visible* evidence
- `cn-mobile-security` — *constrains* what telemetry may collect
- `cn-mobile-runtime-perf` — *interprets* frame/startup field data

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
