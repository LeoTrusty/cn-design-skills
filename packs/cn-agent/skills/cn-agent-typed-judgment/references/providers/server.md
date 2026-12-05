# Server / hosted — typed judgment

## Defaults

- Call judgment from the **host** (middleware / before_tool), never from the
  browser with long-lived keys.
- Per-tenant calibration sets and thresholds when products differ.
- Attribute judgment $ separately from main agent tokens.
- On judge rate-limit: queue or degrade to ask — do not skip gates on L2 tools.
- Audit: state digest, question ids, probs, action, run_id.

## Stress notes

- Shared org policies: judgment may score risk; writes to shared memory stay host-only.
