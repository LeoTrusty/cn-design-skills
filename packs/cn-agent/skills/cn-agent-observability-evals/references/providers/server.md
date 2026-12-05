# Server / hosted — observability & evals

## Defaults

- OpenTelemetry-style traces with agent-specific attributes (tool name, risk tier).
- Tenant-aware retention; export scrubbed eval slices only.
- Canary % of traffic on new prompt/model; auto-rollback on success drop.
- Offline suite in CI; online metrics in product dashboards.
- Join billing events to run ids for true $/task.
- Alert on tool error spikes and HITL reject spikes (policy or UX issue).

## Stress notes

- High cardinality tool args in metrics → use digests / enums.
- Judge model outages → fall back to human sample + outcome metrics.
