# Deep dive — retrieval

## Pipeline sketch

```text
ingest → chunk (+structure) → index (sparse/dense)
query → recall → (rerank) → cap tokens → label as data → generate + cite
```

## Chunking heuristic

- Prefer structure boundaries (headings, sections) over fixed token cuts alone.
- Keep metadata that rebuilds location (path, anchor, version).
- Tables/code: smaller chunks; avoid mixing unrelated sections.

## Hybrid

Sparse catches exact tokens; dense catches paraphrase. Fuse then rerank when
eval shows noise in top-k. Tune with faithfulness + recall, not vibes.

## Citation contract

Host-auditable ids. Answers that depend on KB should fail eval if citations
missing or point to non-retrieved ids.

## Hybrid fusion (RRF)

Sparse and dense scores are not comparable. Prefer **RRF** on ranks
(`Σ 1/(k+rank)`, k often ~60) over raw weighted sums unless scores are
calibrated. Keep both channels' recall metrics separate in evals.

## Parent-Child index

Retrieve at **child** grain (sentence/paragraph/table row group); generate with
**parent** context (section). Online: hit children → map `parentId` → dedupe →
fill parent window under token budget. Eval child Recall@k *and* parent evidence
completeness — parent blow-up can still kill faithfulness.

## ACL: pre-filter, never post-filter

Write `tenant`/`roles` on chunks. Put the authenticated principal into the
vector/BM25 **filter at query time**. Post-filtering global Top-K leaks existence
and steals quota from authorized neighbors. Prompt text is not an ACL boundary.

## Multi-hop placement

Default: **agent loop** (rewrite → retrieve → tool/explore → judge evidence) for
multi-hop questions. Do not start with GraphRAG or chained vector hops on day one.
Escalate to graph only when measured multi-hop failure rate stays high after
chunking + hybrid + rerank are solid.

## Two-day lift order (cheap → expensive)

Dirty parse/chunk → hybrid weights / Top-K → rerank → query rewrite / multi-query
→ Parent-Child → new embedding → graph/agentic last.

## Index generation & deletes

- Pin answers to a **current** version/alias; filter `version==current` at query time.
- Updates: write new chunks → cutover pointer → invalidate caches keyed by
  `index_gen` → delete old. Avoid mixing old+new in one prompt.
- Deletes must clear **source + dense + sparse + answer cache** (four-way), or
  ghosts return.

## Query rewrite safety

Keep the **original query** as one recall channel alongside rewrites. Rewrites
must not invent entities. Prefer wide recall (k≈20–50) then narrow rerank
(final 3–8) under a token budget.

## Chunk strategy by doc type

Route chunkers by `doc_type`: FAQ keep Q+A whole; code by symbol/AST; contracts
Parent-Child; prose recursive+overlap. Do not force one universal chunker.
Codebase RAG: symbol-boundary chunks + path/symbol sparse channel; prefer LSP
tools for precise edit, RAG for “find similar”.

## Entity hard-filter

When the question is bound to an id (product, ticket, policy version), **filter
the candidate pool by that id before** semantic search — prompt “don’t mix
entities” is not enough.

## Embedding versions

Never mix two embedding model versions in one index space. Re-embed fully and
stamp the model id in metadata.

