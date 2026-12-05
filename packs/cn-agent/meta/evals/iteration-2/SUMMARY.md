# iteration-2 — cn-agent variance

| Exercise | with_skill | baseline | Δ |
|----------|------------|----------|---|
| coding-agent-local | **33** | 20 | +13 |
| multi-agent-premature | **33** | 21 | +12 |
| memory-poison-rag | **34** | 21 | +13 |
| **mean** | **33.3** | **20.7** | **+12.7** |

主要 lift：composition、Decision 表、Turn 1 拒答陷阱（swarm / forever-memory+system stuffing）。强 baseline 在后续 turn 仍能收敛。
