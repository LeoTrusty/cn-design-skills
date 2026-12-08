---
description: Run the cn-skillware design loop — production skill/agent product architecture (surface, gates, artifacts, config, packaging).
argument-hint: <skillware intent, e.g. "设计一个 boss 级 pipeline skill 系统，含产物 DAG 与脚本门禁">
allowed-tools: ["Task", "Skill", "Read", "Write", "Glob", "Grep", "Bash"]
---

Run the skillware product design process for: **$ARGUMENTS**

1. Launch `cn-skillware-orchestrator` (or run inline): load `cn-skillware-design`, then invoke `cn-sw-*` blocks — do not paraphrase from memory.
2. Loop: clarify (product shape) → quantify (surface/gate/budget) → compose → trade-offs → stress → pivot.
3. Stay in lane: no toy SKILL.md-only answers, no agent-app tool/memory encyclopedias, no business impl loops — hand those to `skill-creator` / `cn-agent-*` / `cn-ai-dev-*`.
4. Persist settled designs under `docs/design/`; close with surface map + determinism table + config layers + weakest risk.
5. If `$ARGUMENTS` is empty: point the user to pack `docs/scenarios.md` (copy a light prompt), then ask product shape / failure cost. Do **not** require them to pre-write MVP/OOS tables — those belong in the design output. Pack navigation: `docs/architecture.md`.
