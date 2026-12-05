---
description: Run the cn-frontend design loop — clarify, budget, compose blocks, trade-offs, stress-test, diagram.
argument-hint: <UI / product surface to design, e.g. "a dashboard with live filters">
allowed-tools: ["Task", "Skill", "Read", "Write", "Glob", "Grep", "Bash"]
---

Run the frontend design process for: **$ARGUMENTS**

1. Launch `cn-frontend-orchestrator` (or run inline): load `cn-frontend-design`, then invoke `cn-fe-*` building blocks as concerns arise — do not paraphrase from memory.
2. Loop: clarify → quantify (TTI/bundle/state surface) → compose → trade-offs → stress → pivot.
3. Prefer React provider files only when React is named; keep forces generic.
4. Persist settled design under `docs/design/`; diagram with `cn-fe-architecture-diagram`.
5. Close with weakest dimension + next bottleneck.

If `$ARGUMENTS` is empty, ask what surface to design.
