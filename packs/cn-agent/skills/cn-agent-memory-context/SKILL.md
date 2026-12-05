---
name: cn-agent-memory-context
description: >
  This skill should be used when the user asks about agent memory, context
  window, working memory, long-term memory, session state, memory tiers,
  compaction, or whether to remember vs retrieve vs read a live system. Design
  working / long-term memory and context budgeting. For KB/RAG pipeline design
  use `cn-agent-retrieval`. Use it whenever this concern is active, even if they
  do not name `cn-agent-memory-context`.
---

# Memory & context

Separate **what must be in the window this turn** from **what can be retrieved**,
and from **what should persist across sessions**. Memory is not one store — it is
tiers with different durability, trust, and token cost.

Tool results and retrieval are untrusted content until labeled; they compete for
the same context budget as system policy and history.

## When to reach for this

- Context overflows; compaction / summarization design.
- "Remember vs retrieve vs live tool?" placement across tiers.
- Multi-session agents that must remember user prefs or project facts.

## When NOT to

- Pure single-turn Q&A with no tools — keep a short system prompt.
- KB ingest, chunking, hybrid search, citations — `cn-agent-retrieval`.
- System/tool/user channel layout — `cn-agent-prompt-channels`.
- Choosing which model / pricing — `cn-agent-runtime-cost`.
- Trace storage for ops — `cn-agent-observability-evals` (telemetry ≠ memory).

## Clarify first

- **Horizon?** Turn, session, project, org, forever?
- **Writable by the model?** Or only by host after validation?
- **Source of truth?** Chat summary vs DB vs files vs tickets.
- **Stale risk?** How wrong is an outdated memory?
- **PII / secrets?** What must never enter durable stores or vendor logs?

## The options

| Option | Use when |
|--------|----------|
| **Ephemeral working set** (default) | Current goal, open files, last tool receipts |
| **Session scratch** | Multi-turn within one session; discard on end |
| **Durable preferences** | Stable user/org settings with explicit write path |
| **On-demand retrieve (hand off)** | Need corpus evidence this turn — design KB in `cn-agent-retrieval` |
| **Compiled summary / compaction** | History too long; keep decisions + open questions |
| **External state machines** | Workflow progress belongs in app DB, not prose memory |
| **Always-loaded prefs (bounded)** | Tiny stable profile must be present every turn |
| **Structured slots + anchors** | Need recoverable compaction (decision/fact/todo/blocker) |
| **Spill oversized inputs to store** | Giant user pastes; keep path + short proxy in window |
| **Write–manage–read loop** | Durable memory needs ingest, maintenance, gated inject |
| **Branch-local compaction** | Session tree / forks; checkpoint only on current path |
| **Docs as index, code as truth** | Specs/wikis point at codeRefs; never invent "active" without code |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Stuff everything in context | Simple | Cost, latency, lost-in-middle | Window pressure → retrieve + compact |
| Aggressive summarization | Fits window | Detail loss; invented facts | Keep structured scratch for hard facts |
| Always retrieve into window | Access to corpus | Cost, injection, staleness | Hand off pipeline to `cn-agent-retrieval`; keep tiers here |
| Model-writable long-term | "Learns" | Poisoning, drift | Host-gated writes only |
| External workflow state | Reliable progress | Extra integration | Tiny scripts OK in session scratch |

## Behavior under stress

- **Context overflow:** oldest or least-relevant drops; policy must never drop.
  *Mitigate:* pin system + open goal; compact history; retrieve on demand.
- **Memory poisoning:** user/tool text written as "fact". *Mitigate:* typed
  memory records; provenance; no silent promotion from tool output to durable.
- **Stale retrieval:** wrong API version / old policy. *Mitigate:* hand off to
  `cn-agent-retrieval` freshness/ACL; or live read tool for SoT.
- **Lost-in-the-middle:** long middle content ignored. *Mitigate:* short windows;
  put critical instructions at edges; retrieve narrowly.
- **Summary hallucination:** compaction invents decisions. *Mitigate:* structured
  summary schema; preserve raw anchors for critical commits.
- **Compaction mid-utterance:** UX freezes / drops user intent. *Mitigate:* compact
  at turn gaps or after tool batches; keep manual `/compact` separate from auto.
- **Context / tool pollution:** wrong conclusions or bad tool results dominate later
  reasoning. *Mitigate:* mark `isError`; if summary is deeply tainted, **new session**
  and migrate only structured state (goal, paths, verified facts) — not dirty prose.
- **Recall ≠ inject:** retrieved candidates must pass a gate and be **logged** before
  becoming model-visible. *Mitigate:* pre-step inject only after host policy.
- **Memory maintenance on main transcript:** summarizers pollute the user-visible
  thread. *Mitigate:* manage jobs in background / isolated subagent.

**Monitor:** tokens/turn, cache hit rate, memory write rate, compaction
frequency, "forgot instruction" user reports (retrieval metrics → retrieval skill).

## How to apply

1. List facts by horizon and trust; assign a tier (table above).
2. Budget the window: system/policy → goal → scratch → retrieved → history.
3. Define write gates for anything durable (who approves, schema, TTL).
4. Define compaction triggers (token threshold, turn count) and summary schema.
5. Label retrieved/tool content as data via `cn-agent-prompt-channels`.
6. If a KB exists, invoke `cn-agent-retrieval` for ingest/index/retrieve design.
7. Platform notes → `references/providers/<server|local>.md`.
8. Decision table in the answer.

## Dos and don'ts

**Do**
- Prefer structured memory (KV, rows) for preferences and workflow state.
- When retrieving, require citations (details in `cn-agent-retrieval`).
- Keep secrets out of prompts and long-term stores when possible.
- Re-read source of truth for high-stakes facts instead of trusting summary.

**Don't**
- Don't treat chat history as a database.
- Don't auto-write every assistant sentence into long-term memory.
- Don't put the entire corpus in the system prompt.
- Don't mix untrusted tool text into the system/policy channel.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Context window (tokens) | Compaction vs retrieve threshold |
| Avg history tokens/session | When to summarize |
| Corpus size | Hand off to retrieval vs pin vs live tool |
| Memory write volume | Poisoning / storage cost |
| Staleness SLA | Cache TTL / reindex |

## Choosing a provider

Default generic. Hosted multi-tenant vs local IDE → provider notes.

## Related building blocks

- `cn-agent-retrieval` — *owns* KB ingest / index / retrieve / cite
- `cn-agent-prompt-channels` — *places* untrusted data vs policy
- `cn-agent-run-lifecycle` — *scopes* thread vs cross-thread stores
- `cn-agent-runtime-cost` — *prices* tokens & caching
- `cn-agent-tool-protocol` — *feeds* tool results into the window
- `cn-agent-orchestration` — *when* to retrieve / compact mid-loop
- `cn-agent-permissions-sandbox` — *who* may read/write memory stores

## References

- `references/providers/generic.md`
- `references/providers/server.md`
- `references/providers/local.md`
- `references/deep-dive.md`
