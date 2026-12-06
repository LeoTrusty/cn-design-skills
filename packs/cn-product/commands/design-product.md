---
description: Run the cn-product framing loop — problem, hypotheses, metrics, MVP cut, handoff to design packs.
argument-hint: <product / problem to frame, e.g. "生鲜电商小站给普通消费者">
allowed-tools: ["Task", "Skill", "Read", "Write", "Glob", "Grep", "Bash"]
---

Run the product framing process for: **$ARGUMENTS**

1. Launch `cn-product-orchestrator` (or run inline): load `cn-product-design`, then invoke `cn-product-*` blocks — do not paraphrase from memory.
2. Loop: clarify → quantify (outcome metrics) → compose → trade-offs → stress → pivot.
3. Stay thin: no UI route trees, BFF catalogs, QPS designs, or CI YAML — hand those to `cn-*-design`.
4. Persist settled framing under `docs/design/`; close with handoff targets + weakest product bet.
5. If `$ARGUMENTS` is empty, ask whose problem to frame.
