---
name: cn-ai-dev-code-review
description: >
  Multi-axis PR/diff review with L0–Ln scope and severity triage. Covers client
  app surfaces (Web/Mobile/Desktop modals/states/deep-link/permission/sheet) and
  BE contract/second-path/migration risks. Independent from author. Not
  design-doc review.
---

# Code review

Author ≠ reviewer. AI score **cannot** waive critical blockers.

## When

- Diff exists; before merge-ready  
- Autonomy contract requires review stage  

## Review level L0–Ln（按 blast-radius；禁止私下降级）

| Level | Trigger (heuristic) | Scope | Human |
|-------|---------------------|-------|-------|
| **L0** | Docs/format/generated only | Anchors still resolve | None |
| **L1** | Single repo, single surface, tests present | Correctness/tests lite | Optional |
| **L2** | Cross 应用端↔BE same Flow; modal/route-state/permission/sheet on journey | Dual-surface + **same contract SoT** | Spot-check |
| **L3** | Money / PII / auth / **migration** / data loss / dual-write / irreversible | Full axes + irreversible list | **Required** |
| **L4** | Beachhead Flow redraw / multi-repo topology | Link `cn-*-design` + ADR | Required |

**Raise** when: critical surface touched, second writer path changed, no tests, `UNVERIFIABLE`, blast-radius > package, deep-link/auth gate touched.

## Severity（一次坏结果冲击；不按稀有度）

| Sev | Meaning | Merge |
|-----|---------|-------|
| critical / high | Data loss, security expose, silent wrong result, broken path no workaround, **unreconciled dual-write** | Block |
| medium | Bad but noticeable / limited / workaround | Fix or named waive |
| low / nit | Cosmetic | Non-blocking |

Axes: correctness · readability · boundaries · security · tests/evidence · **surface coverage** (client overlays **and** BE job/admin/webhook · mobile permission/deep-link).

## Required output

1. Suggested **L** + justification  
2. Findings by severity (unified triage)  
3. Triage: must-fix / defer / decision-needed  
4. Explicit check: second-path / contract SoT / mobile entry states considered?  
5. Freshness bound to revision; bounded repair  

## Anti-patterns

- Modal/permission/job diffs treated as nit by default  
- "Both CI green" while FE and BE use different contract copies  
- Greptile/score vanity as sole gate  
- Confusing with `cn-design-doc-review`  
- Re-litigating API style guides that belong in `cn-backend-api-design`  

## Distill notes

- BMAD severity; ArcForge PR gate; boss Evidence Wave for high blast; ECC contract-first merge question  
- **REJECT** tool-mandatory scores / stacks  
