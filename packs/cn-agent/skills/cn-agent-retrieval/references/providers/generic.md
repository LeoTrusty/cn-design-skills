# Generic — knowledge base & retrieval

## Defaults

- Retrieve-as-tool; never stuff corpus into system prompt.
- Hybrid sparse + dense when queries mix IDs/names and paraphrase.
- Cap tokens per retrieve; mark truncation; require citations for KB-grounded answers.
- Score floor → abstain or clarify rather than invent.
- Shared/org policy KB: host-writable only; agent proposes, host validates.
- Metadata on chunks: doc_id, section, version, ACL tags, updated_at.

## Anti-patterns

- Top-50 fulltext into system every turn.
- Multi-agent RAG swarm before measuring hybrid+rerank.
- Model-supplied tenant id as the only ACL filter.
