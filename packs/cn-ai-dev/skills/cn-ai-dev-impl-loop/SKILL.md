---
name: cn-ai-dev-impl-loop
description: >
  Execute Isolate → (TDD) implement → self-check → commit for one slice under
  autonomy and Map R2. Prefer red-green-refactor when behavior changes. Hands
  off to verification (R3). Use when tasks are ready and coding is allowed.
---

# Impl loop

One slice at a time. **R0 (and R1 if needed) before coding; R2 while coding.**

## When

- Tasks ready; autonomy allows coding  
- Not research-only / proposal-only stop  

## Loop

1. **Isolate** — dedicated branch/worktree; do not pile on `main`  
2. **Orient (R2)** — open only this slice’s Map surfaces + contract SoT  
3. **TDD when behavior changes** (default):  
   - **RED** — failing test/AC harness first; no prod code before RED seen  
   - **GREEN** — minimal code to pass  
   - **REFACTOR** — structure only; no new behavior  
4. **Self-check** — lint/type/tests you can run; cite exits  
5. **Commit** — small, related; conventional message if repo requires  
6. Hand to `cn-ai-dev-verification` (R3) → write-point A if surfaces/contracts changed  

Docs-only / pure rename may skip RED with explicit note.

## Stop conditions

| Signal | Action |
|--------|--------|
| Map/contract mismatch | Align (R1) or `NEEDS_CONTEXT` — do not invent |
| Missing write-set / RED impossible | Stop; update spec/slice |
| Retry budget exhausted | Report; do not raise cap |
| Irreversible action | Autonomy confirm |

## Required output

1. Branch/worktree id  
2. Surfaces + files touched  
3. RED/GREEN evidence (or explicit skip reason)  
4. Self-check citations  
5. Status: `DONE` / `DONE_WITH_CONCERNS` / `NEEDS_CONTEXT` / `BLOCKED` / `REVISION_NEEDED`  

## Anti-patterns

- Coding on main  
- GREEN without RED for behavior change  
- Expanding slice mid-flight into mega-refactor  
- Skipping R0  

## Distill notes

- rstack isolate; boss/agent-skills/ECC TDD; autonomy R2/R3  
- **REJECT** vendor-specific worktree UIs as required  
