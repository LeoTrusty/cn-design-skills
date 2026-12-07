---
name: cn-ai-dev-impl-loop
description: >
  Execute Isolate → implement → self-check → commit for one slice under the
  autonomy contract. R2 stub — deepen via distill.
---

# Impl loop (R2 stub)

## When
- Tasks ready; autonomy allows coding
- **读点 R2**：开写前已完成 R0（必要时 R1）

## Keep
- Isolate worktree/branch when writing code
- One slice at a time; no silent type flip to mega-refactor
- Open only this slice's Map surfaces + contract SoT; mismatch → align/stop
- Self-check then hand to verification skill（R3）

## Required output
1. Branch/worktree identity
2. Surfaces/files touched (tied to Map rows)
3. Self-check notes
4. Status: DONE / NEEDS_CONTEXT / …

## Later distill
rstack new-feature; Boss/BMAD/agent-skills build loops.
