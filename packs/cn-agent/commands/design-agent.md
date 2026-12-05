---
description: Run the cn-agent design loop for agent-server or local agent systems.
argument-hint: <agent system, e.g. "local coding agent with tools" or "multi-tenant agent API">
allowed-tools: ["Task", "Skill", "Read", "Write", "Glob", "Grep", "Bash"]
---

Run the agent design process for: **$ARGUMENTS**

Load `cn-agent-design`. Quantify tool latency, concurrency, tokens/cost, context window. Invoke `cn-agent-*` blocks. Use `server` vs `local` providers when the deployment model is known.
