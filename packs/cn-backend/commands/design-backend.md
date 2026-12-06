---
description: Run the cn-backend design loop — clarify, estimate, compose blocks, trade-offs, stress-test, diagram.
argument-hint: <system to design, e.g. "a URL shortener" or "WhatsApp at 1B users">
allowed-tools: ["Task", "Skill", "Read", "Write", "Glob", "Grep", "Bash"]
---

Run the backend / distributed-system design process for: **$ARGUMENTS**

Drive this as a collaborative design session using the `cn-backend-skills` pack. Do not jump to a finished architecture.

1. **Launch the orchestrator.** Use the Task tool to run the `cn-backend-orchestrator` agent on the problem above. It loads `cn-backend-design` and composes the building-block skills.
   - If subagent launch is unavailable, run the loop inline: invoke `cn-backend-design` first, then route to building-block skills as each concern arises — invoke each skill, don't paraphrase it. The full catalog (the 20 building blocks, bottom-up layers) is the building-blocks index inside `cn-backend-design`; reach for whichever fit, including the less-obvious ones (`cn-backend-service-decomposition`, `cn-backend-dns`, `cn-backend-sequencer`, `cn-backend-blob-store`, `cn-backend-observability`, `cn-backend-distributed-logging`, `cn-backend-distributed-search`, `cn-backend-task-scheduling`, `cn-backend-sharded-counters`) alongside the core (`cn-backend-requirements-scoping`, `cn-backend-back-of-the-envelope`, `cn-backend-api-design`, `cn-backend-data-storage`, `cn-backend-caching`, `cn-backend-load-balancing`, `cn-backend-messaging-streaming`, `cn-backend-consistency-coordination`, `cn-backend-resilience-failure`, `cn-backend-content-delivery`, `cn-backend-scaling-evolution`). For "monolith vs microservices / where are the service boundaries", that is `cn-backend-service-decomposition`.

2. **Work the loop out loud:** clarify requirements (functional / non-functional / out-of-scope) → estimate scale with numbers → propose a high-level design + API → articulate trade-offs (solves / worsens / when-to-change) per major choice → stress-test failure modes → iterate, pivoting the affected part when a constraint changes.

3. **Ask** a clarifying question whenever an answer is load-bearing (consistency model, single vs multi-region, sync vs async) and cannot be assumed safely. Treat the user as a collaborator, not an audience.

4. **Capture & persist** the running design with the `cn-backend-design` skill's design-doc template, write settled artifacts under `docs/design/<system>.md`, and when it stabilizes render with `cn-backend-architecture-diagram`.

5. **Score, then close.** Rate the design with the quality bar + Quick Diagnostic in `cn-backend-design`'s `references/failure-modes.md`, state the weakest dimension, then name the current bottleneck and what would change at the next order of magnitude. Never claim the design is perfect.

If `$ARGUMENTS` is empty, ask the user what system they want to design (and at what rough scale) before starting.
