# Server / hosted — runtime & cost

## Defaults

- Per-tenant and per-run quotas; hard reject when exceeded.
- Prefer vendor prompt caching: stable system + tools first.
- Queue and concurrency limits to protect upstream rate limits.
- Stream tokens for interactive UX; batch for offline jobs.
- Attribute cost to customer/feature for unit economics.
- Canary expensive models; default mid-tier if quality holds.

## Stress notes

- Fan-out multi-agent without a parent budget → cost explosions.
- Logging full prompts to cold storage can exceed model $ — sample/redact.
