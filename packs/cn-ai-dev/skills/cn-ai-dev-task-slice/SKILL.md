---
name: cn-ai-dev-task-slice
description: >
  Break impl-spec into atomic vertical slices with dependencies, write-sets, and
  per-task verification steps. Prefer small diffs. Use after impl-spec, before
  impl-loop.
---

# Task slice

Vertical slices beat horizontal layers. Each task: **do → verify → (then next)**.

## When

- After `cn-ai-dev-impl-spec` (or refactor-wave plan)  
- Before `cn-ai-dev-impl-loop`  

## Rules

1. **Atomic** — one coherent outcome; prefer S/M (~handful of files)  
2. **Dependency order** — list blockers; parallel only if write-sets disjoint  
3. **Write-set** — files/packages expected; overlap ⇒ serialize  
4. **Per-task Verify** — concrete command or check (not “test later”)  
5. **Map surfaces** — each task names surface ids it may touch (R2)  
6. **Out of scope** — notice-but-don’t-touch list  

## Required output

1. Ordered task table: `id | intent | depends-on | write-set | verify | surfaces`  
2. Parallelization notes (or “none”)  
3. Stop conditions → escalate to autonomy / human  

## Anti-patterns

- Horizontal “all APIs then all UI” without shippable vertical  
- Tasks without verify  
- Parallel tasks editing the same files  
- Smuggling refactor/feature into unrelated slice  

## Distill notes

- agent-skills planning + incremental; boss tasks write-set; BMAD story→plan  
