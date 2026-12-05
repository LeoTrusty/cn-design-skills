# Server / hosted — memory & context

## Defaults

- Tenant-isolate all durable memory and vector indexes.
- Prefer server-side session store over stuffing cookies with history.
- Prompt caching: stable system + tool schemas first; volatile user/tool last.
- PII: retention policy, redaction before logs/embeddings when required.
- Shared org memory: explicit ACL; don't leak across workspaces.
- Workflow state in your DB; agent reads via tools, doesn't invent progress.

## Stress notes

- Hot sessions → cache thrash if prefixes change every turn; stabilize prefixes.
- Cross-user retrieval bugs are security incidents — test tenant filters.
