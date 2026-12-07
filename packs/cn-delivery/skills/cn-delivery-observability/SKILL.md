---
name: cn-delivery-observability
description: >
  This skill should be used when designing release evidence, deploy markers,
  canary analysis signals, or delivery-plane observability that attributes CFR
  and MTTR in software delivery / CI/CD / platform design. Use whenever this
  concern is active, even if they do not name `cn-delivery-observability`.
---

# Release evidence and deploy markers

Emit **deploy events** and version/digest in runtime so progressive analysis and
incident attribution are possible. Own **delivery-plane evidence**, not product
journey analytics.

App RUM / product journeys → link `cn-fe-observability` / `cn-mobile-observability`.  
Service SLO deep-write → link `cn-backend-observability`. Do not duplicate them here.

## When to / When NOT

**When:** canary/progressive analysis; CFR/MTTR attribution; promote audits;
"did this version cause it?"

**NOT:** rebuilding full APM/RUM stacks; product funnel analytics.

## Clarify first

- What fails if this slice is wrong?
- Blast radius of a bad change?
- Who owns the deploy marker pipeline vs dashboards?
- Which golden signals gate advance/abort for progressive delivery?

## The options

| Option | Use when |
|--------|----------|
| **Minimal deploy marker** | Version/digest + time + actor on every promote/cut |
| **Marker + analysis window record** | Progressive steps need pass/fail evidence |
| **Runtime version exposition** | Incidents need "what am I running?" without dig through CI |
| **Shared delivery dashboard** | Multi-team promote visibility |
| **Link-out to app/SLO stacks** | Deep RUM/SLO already owned elsewhere |

## Trade-offs

| Option | Solves | Worsens | Change it when… |
|--------|--------|---------|-----------------|
| Minimal marker | CFR/MTTR attribution baseline | Weak canary decisions | Progressive needs analysis records |
| Marker + analysis record | Objective advance/abort | Storage/noise | Windows too chatty → sample CRITICAL only |
| Rich shared dashboards | Org visibility | Alert storms / orphan pages | No owner → delete or assign |
| Deep copy of app RUM here | — | Ownership violation | Always link out instead |

## Behavior under stress

| Failure | Mitigation ladder |
|---------|-------------------|
| Deploy without marker | Block progressive advance; treat as incomplete promote |
| Alert storms on roll | Scope alerts to changed service + marker annotations |
| Missing page owner | Require owner tag; delete orphan boards |
| Analysis on vibes | Require SLO-class signals (error, latency, business success) |
| Marker ≠ running digest | Expose digest in runtime; verify on canary start |

**Default evidence fields:** version/digest, timestamp, operator/system actor,
target env, analysis window result (pass/fail/abort + signals).

## How to apply

1. Clarify who needs attribution and which signals gate progressive steps.
2. Require deploy markers on every in-scope promote/cut.
3. For canary: wire objective signals into `cn-delivery-progressive-delivery`.
4. Link app/SLO stacks — do not fork them.
5. Decision | Solves | Worsens | Change it when…
6. Stress: missing marker, alert storm, vibe-based analysis.
7. Provider → `references/providers/<x>.md` if named; else generic.

## Dos and don'ts

**Do:** Marker every promote/cut; use objective signals for analysis;
keep ownership boundaries with FE/BE observability.

**Don't:** Equate green CI with prod authz; deep-write product analytics here.

## Numbers that matter

| Signal | Why |
|--------|-----|
| % promotes with complete markers | Attribution coverage |
| Analysis false-abort rate | Flap into rollback |
| Time marker→visible in runtime | Incident readiness |

## Choosing a provider

Read `references/providers/<platform>.md` when named; else `generic.md`.

## Related

- `cn-delivery-design` — *orchestrates*
- `cn-delivery-dora-budget` — *consumes* evidence for CFR/MTTR
- `cn-delivery-progressive-delivery` — *gates* on analysis signals
- `cn-delivery-rollback` — *uses* markers to choose rollback target
- `cn-fe-observability` / `cn-mobile-observability` / `cn-backend-observability` — *link out*
