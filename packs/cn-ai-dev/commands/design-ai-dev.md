---
description: Run the cn-ai-dev engineering loop — change type, lean context, autonomy gates, impl/research/refactor recipes.
argument-hint: <change intent, e.g. "棕地迭代：鲜到家加满减优惠券，高自治到 built">
allowed-tools: ["Task", "Skill", "Read", "Write", "Glob", "Grep", "Bash"]
---

Run the AI-dev engineering process for: **$ARGUMENTS**

1. Launch `cn-ai-dev-orchestrator` (or run inline): load `cn-ai-dev-design`, then invoke `cn-ai-dev-*` blocks — do not paraphrase from memory.
2. Loop: clarify (change type) → quantify (autonomy budget) → compose → trade-offs → stress → pivot.
3. Stay in lane: no product MVP essays, no distributed architecture encyclopedias, no CI YAML platforms — hand those to `cn-product-*` / `cn-*-design` / `cn-delivery-*`.
4. Persist settled plans under `docs/design/` (or project convention); close with autonomy gates + weakest risk.
5. If `$ARGUMENTS` is empty, ask what change type / outcome they want.
