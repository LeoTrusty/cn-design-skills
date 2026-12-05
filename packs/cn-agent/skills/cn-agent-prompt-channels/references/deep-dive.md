# Deep dive — prompt channels

## Trust map

| Channel | Trust | May expand authority? |
|---------|-------|------------------------|
| Host system/developer | Trusted | Yes (by definition) |
| End-user ask | Untrusted intent | No — host still gates tools |
| Tool / MCP / browser | Untrusted | No |
| Retrieved KB | Untrusted | No |
| Durable shared memory | Dangerous if agent-writable | Host-write only |

## Pattern ladder

1. Role separation + policy text
2. JSON / structured envelopes
3. Plan-then-execute (fixed action list)
4. Quarantine LLM (no tools) → schema fields → privileged planner
5. Action-selector (no tool feedback)

Climb only with measured injection risk.
