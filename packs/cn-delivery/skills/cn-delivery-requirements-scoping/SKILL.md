---
name: cn-delivery-requirements-scoping
description: >
  This skill should be used when scoping software delivery, CI/CD requirements,
  env matrix, release stakeholders, or clarifying a vague "design our pipeline"
  ask. Turn a vague delivery prompt into functional scope, constraints, and
  explicit out-of-scope. Use whenever this concern is active.
---

# Requirements scoping (delivery)

Turn a vague delivery ask into: **what must ship safely**, **numbers that shape
the pipeline**, and **explicit out-of-scope**.

## When to / When NOT

**When:** open-ended delivery design; new product needing first pipeline; mid-design new constraint (compliance, multi-region).  
**NOT:** picking a single GitHub Action syntax detail; pure app feature scoping (`cn-*-requirements-scoping`).

## Clarify first

- Who deploys? (devs self-serve vs platform team)
- What artifacts? (web, services, mobile, data jobs)
- Env matrix? (dev/stage/prod; preview apps?)
- Compliance / change calendar / freeze?
- Blast radius acceptable on bad release?

## Method steps

1. Restate one sentence: actor + delivery outcome.
2. List user-visible delivery capabilities (promote, rollback, evidence…).
3. Rank 2–4 MVP capabilities; name exclusions.
4. Journey table: PR→merge→env→prod (+ empty/error/deny: blocked gate, failed deploy, denied prod).
5. Hand budgets to `cn-delivery-dora-budget`.

## Pitfalls

- Solution-shaped reqs ("we need Argo") → rewrite as need.
- Silent prod access model.
- Mixing app product MVP with delivery MVP.

## Related

- `cn-delivery-dora-budget` — *quantifies* next
- `cn-delivery-design` — *orchestrates*
