# Server / hosted — retrieval

## Defaults

- Per-tenant (or per-workspace) indexes; query filters bind server principal.
- Nearline reindex with lag SLO; critical facts also exposed as live read tools.
- Separate embedding/rerank spend attribution per tenant.
- Redact secrets/PII before embed; retention policy on raw docs.
- Rate-limit retrieve fan-out inside agent loops.

## Stress notes

- Hot corpus updates → version pins in citations; dual-read during reindex.
- Cross-tenant eval cases are security tests, not optional.
