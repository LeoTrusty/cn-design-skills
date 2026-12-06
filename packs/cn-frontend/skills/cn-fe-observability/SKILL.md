---
name: cn-fe-observability
description: >
  This skill should be used when the user asks about frontend observability, RUM,
  Core Web Vitals field data, client error monitoring, source maps, release
  identity, telemetry, or post-deploy alerts. Design how the UI proves health
  after ship. Use it whenever this concern is active, even if they do not name
  `cn-fe-observability`.
---

# Frontend observability

Make production **evidence-bearing**: field Web Vitals, client errors with
release identity, journey signals, and alerts with owners. A green deploy only
proves the platform accepted an artifact.

Budgets live in `cn-fe-ux-budget`; this block owns **measurement, correlation,
and operational response**.

## When to reach for this

- Designing RUM / CWV collection and dashboards.
- Error monitoring, source maps, release tagging.
- Post-release smoke + regression alerts.
- Privacy/sampling for browser telemetry.

## When NOT to

- Setting the LCP/INP numbers themselves — `cn-fe-ux-budget`.
- Feature rollout mechanics — `cn-fe-feature-flags`.
- Backend APM-only with no browser surface (still pair for traces).

## Clarify first

- **Which journeys** must prove healthy after release?
- **Field vs lab?** Prefer p75 field for gates; lab for diagnosis.
- **Release identity** — commit SHA / artifact digest on every event?
- **PII / sampling** — what must never leave the browser?
- **Alert owner** — who pages when error rate or CWV regresses?

## The options

| Option | Use when |
|--------|----------|
| **RUM Web Vitals** (default for UX health) | Need field LCP/INP/CLS by route/device |
| **Client error monitoring + source maps** | Need actionable stacks in production |
| **Release-correlated telemetry** | Prove "errors rose after this deploy" |
| **Journey / product markers** | Funnel success + technical failure together |
| **Synthetic / Lighthouse in CI** | Catch regressions pre-prod (warn vs hard-block) |
| **Privacy-minimized sampling** | High traffic or regulated data |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| RUM CWV | Real-user truth; CrUX-aligned | Volume/cost; needs route labels | Tiny internal tool → lab + smoke may suffice |
| Error + sourcemaps | Debuggable production | Map handling / leak risk if public | Maps must stay private to error backend |
| Release correlation | Fast bisect / rollback confidence | Discipline to stamp every build | Multi-artifact deploys → stamp per artifact |
| Journey markers | Ties UX to business | Cardinality if unbounded URLs | High-card labels → bucket routes |
| Synthetic CI | Cheap early signal | Lab optimism | Field disagrees → promote RUM as gate |
| Sampling | Cost + privacy | Miss rare bugs | Critical paths → higher sample or always-on errors |

## Behavior under stress

- **Console ≠ observability:** users leave; you never see it.
  *Mitigate:* structured events to a telemetry backend.
- **No release id:** "errors up" cannot map to a deploy.
  *Mitigate:* stamp SHA/digest on app + error SDK.
- **Public source maps:** source leakage.
  *Mitigate:* upload maps privately; block public `*.map` listing.
- **High-cardinality metrics:** raw URLs / user ids explode series.
  *Mitigate:* route templates; bounded error kinds.
- **Alert without owner/runbook:** pages nobody.
  *Mitigate:* threshold + owner + rollback/kill-switch link (`cn-fe-feature-flags`).

**Monitor:** CWV p75 by route, JS error rate by release, failed asset %,
critical-journey success, alert MTTA.

## How to apply

1. List critical journeys + budgets (`cn-fe-ux-budget`).
2. Choose RUM + error monitoring; define release stamp.
3. Define alert thresholds and owners; link rollback path.
4. Privacy/sampling review.
5. Platform → providers.
6. Decision table.

## Dos and don'ts

**Do:** Prefer field p75; stamp releases; keep maps private; alert with owners.  
**Don't:** Gate only on Lighthouse median; don't log secrets/PII; don't treat console as prod telemetry.

## Numbers that matter

| Quantity | Why |
|----------|-----|
| CWV p75 / % good | Ship gate vs diagnose |
| Error rate Δ vs previous release | Rollback trigger |
| Sample rate | Cost vs coverage |
| Source-map resolve success | Actionability |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-fe-ux-budget` — *sets* targets this skill measures
- `cn-fe-feature-flags` — *links* kill-switch / experiment metrics
- `cn-fe-error-ux` — *user-visible* recovery; this skill *ops-visible* evidence
- `cn-fe-web-security` — *constrains* what telemetry may collect

## References

- `references/providers/generic.md`
- `references/deep-dive.md`
- [web.dev — Measure Web Vitals](https://web.dev/articles/vitals-measurement-getting-started)
- [web.dev — Source maps](https://web.dev/articles/source-maps)
