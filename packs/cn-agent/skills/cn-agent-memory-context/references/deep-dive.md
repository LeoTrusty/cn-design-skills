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
