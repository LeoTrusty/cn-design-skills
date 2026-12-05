# Server / hosted — orchestration

## Defaults

- Durable job / run id; resume after worker restart.
- Queue long tasks; stream progress events to the client.
- Idempotent step execution where possible (replay-safe).
- Per-run budget enforced server-side (not only in the prompt).
- Fan-out workers with isolation; merge via typed results.
- Timeouts per step and per run; dead-letter on repeated fail.

## Stress notes

- Dual runners for same run id → lease / lock.
- Client disconnect ≠ cancel unless explicit; define cancel semantics.

## Delivery boundary

- Loop logic stays here; thread/run ids, streams, resume/cancel →
  `cn-agent-run-lifecycle`.
