---
name: cn-ai-dev-decision-docs
description: >
  Capture hard-to-reverse engineering decisions as ADR/decision cards with
  alternatives, consequences, verification path, and reversal triggers. Maintain
  decision ladder review→plan→tasks and detect doc drift. Use when choosing
  stacks, boundaries, migrations, or recording why a change was made.
---

# Decision docs

**No motive → no decision.** Prefer disk ADRs over chat-only rationale.

## When

- ≥2 real alternatives with lasting consequences  
- Refactors, migrations, contract changes, new boundaries  
- Closing a research spike with a promote/no-promote call  
- Settled engineering doc needs Decision delta  

## Decision ladder (Boss-shaped)

| Stage | Question | Artifact |
|-------|----------|----------|
| **review** | Should we do this at all / which option? | Decision / ADR draft |
| **plan** | How do we sequence work? | Plan with dependencies |
| **tasks** | Which files/tests change? | Task list (→ `cn-ai-dev-task-slice`) |

Do not jump to tasks while review-stage alternatives are unnamed.  
Hard-to-reverse / high-confidence claims：站稳前走 autonomy **doubt**（CLAIM→falsify→reconcile），再写入 ADR。

## ADR minimum fields

1. Context / motive (requirement, invariant, risk)  
2. Decision  
3. Alternatives considered (≥1 real alternative; "do nothing" counts)  
4. Consequences (good / bad)  
5. **Verification path** (test, metric, review evidence)  
6. **Reversal trigger** (observable signal to revisit)  
7. Status: proposed / accepted / superseded  

Optional: Complexity ledger — **multi-dimension**, never a single vanity score that
hides a weak axis (ArcForge).

## Options

| Option | Use when | Avoid when |
|--------|----------|------------|
| **Lightweight decision card** | Small, reversible | Cross-team contract / data migration |
| **Numbered ADR + index** | Hard to reverse / many readers | One-line typo fixes |
| **Append-only ledger** | Rapid spikes / experiments | Replacing careful ADR for platform choices |
| **Drift audit** | Docs disagree with code | Using audit as excuse to rewrite product scope |

## Required output

1. Ladder stage in play (review/plan/tasks)  
2. Decision table rows: `Decision | Solves | Worsens | Change it when…`  
3. ADR or card body (or explicit "deferred — reversible, no ADR")  
4. Index update instruction (History role)  
5. Links from Map/Constitution only if behavior rules change  

## Anti-patterns

- ADR that is a feature changelog  
- Alternatives that are strawmen  
- "AI recommended X" as sole motive  
- Merging domain glossary into ADR (keep CONTEXT separate)  
- Pretending design-pack architecture settled here without linking `cn-*-design`  

## Distill notes

- ECC architecture-decision-records; agent-skills documentation-and-adrs;
  ArcForge Think/Verify + reversal; Boss architecture decision tables — **KEEP**.  
- **REJECT** forcing every commit to an ADR; reject product PRD templates here.
