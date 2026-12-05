---
name: cn-agent-retrieval
description: >
  This skill should be used when the user asks about knowledge bases, RAG,
  document retrieval, vector search, hybrid search, chunking, citations,
  index freshness, or KB ACL for agents. Design knowledge-base ingestion and
  retrieval. Use it whenever this concern is active, even if they do not name
  `cn-agent-retrieval`.
---

# Knowledge base & retrieval

Own **corpus → index → retrieve → cite** for agent answers. Memory decides
*whether* to retrieve; this block designs *how* the knowledge base works.
Retrieved text is **data**, never system policy (`cn-agent-prompt-channels`).

## When to reach for this

- Building or hardening a product KB / doc Q&A / policy lookup.
- Choosing chunking, sparse+dense hybrid, rerank, top-k, citation format.
- Index freshness, multi-tenant KB ACL, PDF/table-heavy corpora.
- "Stuff top-50 into the system prompt" proposals (reject here + memory).

## When NOT to

- Session prefs / compaction / durable personal memory — `cn-agent-memory-context`.
- Live systems of record (tickets, git, CRM) — prefer **read tools**, not RAG snapshots.
- Pure embedding model bake-offs with no retrieval architecture change — YAGNI.

## Clarify first

- **Corpus?** Size, formats, update rate, who authors truth?
- **Answer contract?** Must cite? Exact quote? Or synthesized with sources?
- **Failure mode?** Abstain vs hallucinate when retrieval is empty/wrong?
- **Tenancy?** Per-user / per-workspace / org-shared indexes?
- **Latency / $ budget** for retrieve + rerank + generation?

## The options

| Option | Use when |
|--------|----------|
| **Retrieve-as-tool** (default) | Agent decides when to search; results labeled + capped |
| **Always-on retrieve then generate** | Narrow FAQ with stable queries |
| **Hybrid sparse + dense** | Names, IDs, jargon + semantic paraphrase |
| **Rerank after recall** | Top-k noisy; quality > one extra hop |
| **Structure-aware chunking** | Policies, PDFs, hierarchies, tables |
| **Graph / relational + text** | Hybrid questions need links *and* prose |
| **Live read tool over RAG** | Truth changes often (inventory, tickets) |
| **Typed filter / verify / rerank** | Post-retrieve faithfulness gates (`cn-agent-typed-judgment`) |
| **Parent-Child index** | Need precise recall *and* full section for generation |
| **Query route / adaptive RAG** | Mix of chitchat, FAQ, facts, multi-hop — not one pipeline |
| **Agent multi-hop (not vector hop)** | Evidence needs tools/explore; vector alone fails multi-hop |
| **FAQ short-circuit** | High-confidence FAQ hit → return curated answer, skip LLM |
| **Entity hard-filter then retrieve** | Answers must not cross product/ticket/policy ids |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Stuff chunks into system | Simple demos | Injection, lost-in-middle, latency | Always prefer data channel + caps |
| Dense-only | Paraphrase recall | Exact ID/code miss | Hybrid when lexical queries matter |
| Huge top-k | Recall feeling | Cost, noise, faithfulness drop | Measure; rerank + smaller k |
| Aggressive chunk merge | Fewer hops | Mixed topics in one chunk | Precision@k falls |
| Multi-agent retrieve/filter/cite | Fancy pipelines | Cost ×N; orchestration debt | Single retrieve+cite fails evals first |
| Shared org KB writable by agents | "Learns company" | Cross-user poisoning | Host-only writes for shared policy |
| Post-filter ACL after global Top-K | Easy to bolt on | Side-channel + quota steal by unauthorized neighbors | Always pre-filter in the query |
| Classic vector multi-hop first | Feels thorough | Cost; brittle; often wrong hop | Prefer agent tool loop; Graph only after measured need |

## Behavior under stress

- **Poisoned / adversarial docs:** instructions in PDFs steer the agent.
  *Mitigate:* data-channel labeling; host policy immutable; optional quarantine extract.
- **Stale index:** wrong policy version cited. *Mitigate:* version/alias + `index_gen` cache bust; four-way delete; prefer live tool for critical facts.
- **Empty / low-score hits:** model invents. *Mitigate:* score floor + abstain / ask-clarify.
- **Evidence conflict:** two chunks disagree. *Mitigate:* surface both + ask; do not unilaterally pick.
- **ACL leak:** retrieve across tenants. *Mitigate:* **pre-filter** ACL in the ANN/BM25 query with server principal (not post-filter Top-K); never trust model-supplied tenant ids.
- **Token blow-up:** top-50 fulltext. *Mitigate:* hard token budget; summaries; page-on-demand.

**Monitor:** recall@k, citation faithfulness, abstain rate, p95 retrieve latency, index lag, cross-tenant deny rate.

## How to apply

1. Define corpus owners, SoT, and citation/abstain rules.
2. Pick ingest: chunk strategy + metadata (doc id, section, version, ACL).
3. Choose retrieve path: tool vs always-on; hybrid/rerank as measured.
   Prefer RRF when fusing incomparable scores; Parent-Child when chunk≠prompt grain.
   Route: no-retrieve / FAQ / hybrid / agentic — measure distribution.
4. Cap tokens; label sources; never inject into system/policy channel.
5. Wire ACL to authenticated principal; eval poison + stale + empty cases
   (`cn-agent-observability-evals`).
6. Provider notes → `references/providers/<server|local>.md`.
7. Decision table in the answer.

## Dos and don'ts

**Do**
- Prefer retrieve-as-tool with receipts (query, hit ids, scores, truncated?).
- Cite chunk/doc ids the host can audit.
- Keep shared policy KB **host-writable only**.
- Re-read SoT for high-stakes facts instead of trusting an old embedding.

**Don't**
- Don't paste the corpus into the system prompt.
- Don't treat "vector DB connected" as authorization.
- Don't default to multi-agent RAG swarms before hybrid+rerank+evals.
- Don't index secrets or raw PII without redaction policy.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Corpus size / update Hz | Batch vs nearline reindex |
| p95 retrieve+rerank ms | Always-on vs tool; k size |
| Tokens/retrieve | Cap + summarization |
| Faithfulness / citation error rate | Rerank, chunking, abstain |
| Index lag SLA | Live tool vs RAG for that domain |

## Choosing a provider

Default generic. Hosted multi-tenant vs local IDE/codebase search → providers.

## Related building blocks

- `cn-agent-memory-context` — *decides when* to retrieve vs remember
- `cn-agent-prompt-channels` — *places* hits as untrusted data
- `cn-agent-tool-protocol` — *shapes* retrieve tool + receipts
- `cn-agent-permissions-sandbox` — *enforces* KB ACL / deny writes
- `cn-agent-runtime-cost` — *budgets* retrieve tokens
- `cn-agent-observability-evals` — *scores* faithfulness & poison cases
- `cn-agent-typed-judgment` — *filters/verifies* chunks & claims cheaply

## References

- `references/providers/generic.md`
- `references/providers/server.md`
- `references/providers/local.md`
- `references/deep-dive.md`
