---
name: cn-ai-dev-refactor-wave
description: >
  Plan behavior-locked refactor waves: lock behavior, extract one boundary,
  prove, expand. Ban feature smuggling. Use when router type is refactor.
---

# Refactor wave

Structure change with **behavior locked**. Feature work = separate iterate.

## When

- Router type = refactor  
- Extract shared mechanics / clear boundaries without product AC change  

## Wave recipe

1. **Behavior lock** — tests/fixtures/goldens green **before** structure edit  
2. **Extract one** capability block (orchestration vs shared mechanics)  
3. **Replace one caller** → verify  
4. **Expand** only after green  
5. Scope-creep ban list (no new product behavior)  

Prefer existing architecture conventions; no speculative frameworks.

## Required output

1. Behavior-lock evidence  
2. Wave plan (extract → one caller → verify → expand)  
3. Ban list / OOS  
4. Suggested review level (usually L2; money paths L3)  

## Anti-patterns

- Refactor + feature in one wave  
- Extract without lock  
- God-service extraction theater  
- Rewriting product scope  

## Distill notes

- rstack code-structure; agent-skills simplification; incremental scope discipline  
