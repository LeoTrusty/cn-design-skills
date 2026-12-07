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

**Approve standard：** 整体健康明确提升即可批——不要求写成你会写的完美版。  
结构问题须给 **具名补救**（抽模型/dispatcher、删抽象、拆编排、拆大文件…），优先「减少读者须持概念数」而非同复杂度搬家。  
**禁同 PR** 夹带无关重构（小 rename 除外）；feature+refactor = 两次变更。

## Required output

1. Suggested **L** + justification  
2. Findings by severity (unified triage)  
3. Triage: must-fix / defer / decision-needed — 结构项附 **named remedy**  
4. Explicit check: second-path / contract SoT / mobile entry states considered?  
5. Freshness bound to revision; bounded repair  
6. Verdict lean：**approve if health↑** / request-changes / block  

## Anti-patterns

- Modal/permission/job diffs treated as nit by default  
- "Both CI green" while FE and BE use different contract copies  
- Greptile/score vanity as sole gate  
- Blocking solely because style ≠ reviewer’s preferred rewrite  
- Naming smells without a structural remedy  
- Confusing with `cn-design-doc-review`  
- Re-litigating API style guides that belong in `cn-backend-api-design`  

## Distill notes

- BMAD severity; ArcForge PR gate; boss Evidence Wave for high blast; ECC contract-first merge question  
- **REJECT** tool-mandatory scores / stacks  
