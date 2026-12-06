---
name: cn-delivery-dora-budget
description: >
  This skill should be used when setting DORA metrics, deployment frequency,
  change lead time, change failure rate, MTTR, or other delivery performance
  budgets that force pipeline architecture. Use whenever this concern is active.
---

# DORA & change budgets

Write **numbers that force delivery architecture**. Without budgets, "faster CI"
is taste.

## When to / When NOT

**When:** after scoping; anyone says "ship faster" / "more reliable releases" without numbers.  
**NOT:** invent fake precision; skip measurement forever after setting targets.

## Clarify first

- Product class? (internal tool vs regulated prod)
- Who feels lead time? (dev laptop → prod)
- Field vs aspirational targets?

## Method steps

1. Name critical delivery journeys (hotpath service vs docs site).
2. Set starter gates (org baseline; mark **初值待测** if speculative):
   - Deployment frequency
   - Lead time for change
   - Change failure rate
   - MTTR
3. Map miss → forced moves (slow lead time → smaller batches / better gates; high CFR → canary + better tests; high MTTR → rollback automation).
4. Write assumptions beside numbers.
5. Hand off to compose skills.

## Numbers that matter (starter)

| Budget | Good starting conversation | Forces |
|--------|---------------------------|--------|
| Deploy frequency | Team-set (e.g. daily / on-merge) | Batch size; auto-promote policy |
| Lead time | Hours→days band | CI length; review; env waits |
| Change fail rate | ≤ ~15% conversation starter | Canary; test pyramid; progressive |
| MTTR | Minutes→hours band | Rollback automation; runbooks |
| Prod promote sign-off | 0 / 1 / CAB | Gate placement |

Silent invent-stricter than prior without evidence = contract miss.

## Related

- `cn-delivery-requirements-scoping` — *feeds* journeys
- `cn-delivery-ci-gates` / `cn-delivery-release-strategy` — *spend* budgets
