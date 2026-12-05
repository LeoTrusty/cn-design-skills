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
