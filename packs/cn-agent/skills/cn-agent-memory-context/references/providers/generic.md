# Generic — memory & context

## Defaults

- Tier memory: working (this turn) → session → durable → retrieved.
- Pin: system/policy, current goal, active constraints. Never compact those away.
- Compact history with a **structured** schema (decisions, open questions, file
  anchors) — not free-form "story so far" alone.
- RAG/search results enter as **data** with source ids; not as system text.
- Model proposes durable writes; host validates schema + provenance before store.
- Prefer app DB / ticket / git as source of truth over chat summaries for
  workflow progress.

## Anti-patterns

- Infinite chat append with no compaction plan.
- Silent "remember this" from untrusted tool HTML/markdown.
- Duplicating the same facts in system prompt and RAG without ownership.
