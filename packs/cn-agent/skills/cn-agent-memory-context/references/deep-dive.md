# Deep dive — memory & context

## Tiers

| Tier | Durability | Trust | Typical content |
|------|------------|-------|-----------------|
| Working | Turn | Host-built | Goal, receipts, open files |
| Session | Until end | Mixed | Dialogue, temp notes |
| Durable | Cross-session | Host-gated | Prefs, project facts |
| Retrieved | On demand | Source-labeled | Docs, tickets, code |

## Budgeting heuristic

Order of eviction under pressure:

1. Redundant retrieved chunks
2. Old tool payloads (keep receipts + digests)
3. Early conversational turns (after structured compact)
4. Never: system/policy, active goal, safety constraints

## Compaction schema (example fields)

- `goal` — current objective
- `decisions[]` — what was decided and why (short)
- `open_questions[]`
- `artifacts[]` — paths, ids, URLs that matter
- `risks[]` — known failure modes still open

## Memory vs RAG vs tools

- **Memory**: small, personal/project, often writable.
- **RAG**: large, mostly read, citation-heavy.
- **Tools**: live systems of record (DB, git, APIs).

If the truth changes often, prefer a **read tool** over memorizing a snapshot.

## Compressible vs pinned

Never compact away: system/policy, latest user instruction, permission constraints,
critical diffs/error stacks. Prefer structured slots (decision / fact / todo /
blocker) with message-id or path anchors so summaries are indexes, not endpoints.

## Pollution → new session

When wrong plans are already baked into multi-turn summaries, continuing in the
dirty window often fails. Open a fresh session; carry only structured verified
state. Mark erroneous tool results so they are not re-promoted into durable memory.

## Spill oversized inputs

Before the model call, if a user message exceeds a byte/token cap, persist the
full blob and replace the in-window copy with a short proxy + path. The model
reads on demand via tools. Compaction summarizes history; it does not delete the
durable session log.

## Write–manage–read (not “a vector DB”)

Durable memory is a loop: **write** (tool/event → store) → **manage** (dedupe,
decay, consolidate off the main transcript) → **read** (recall candidates) →
**gate + inject** (only then model-visible and logged). Long-term memory ≠ RAG
corpus; do not share parent long-term memory into children by default — use
project scope, workspace files, or explicit tool results.

## Branch-local compaction

On a session tree, compaction checkpoints apply along the **current leaf
ancestors** only. Sibling branches do not inherit summaries. Keep tool_use /
tool_result pairs intact across cut points.

