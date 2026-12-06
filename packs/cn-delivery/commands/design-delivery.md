---
description: Run the cn-delivery design loop — clarify, DORA budgets, compose delivery blocks, trade-offs, stress-test, diagram.
argument-hint: <delivery / platform surface, e.g. "CI/CD for a Next app + 3 services">
allowed-tools: ["Task", "Skill", "Read", "Write", "Glob", "Grep", "Bash"]
---

Run the delivery / platform design process for: **$ARGUMENTS**

1. Launch `cn-delivery-orchestrator` (or run inline): load `cn-delivery-design`, then invoke `cn-delivery-*` building blocks as concerns arise — do not paraphrase from memory.
2. Loop: clarify → quantify (DORA / change budgets) → compose → trade-offs → stress → pivot.
3. Prefer `providers/generic.md` until a CI/cloud vendor is named; do not invent stack-specific APIs.
4. Persist settled design under `docs/design/`; diagram with `cn-delivery-architecture-diagram`.
5. Close with weakest dimension + next bottleneck. Link FE/BE observability and in-app flags — do not duplicate those packs.

If `$ARGUMENTS` is empty, ask what delivery surface to design.
