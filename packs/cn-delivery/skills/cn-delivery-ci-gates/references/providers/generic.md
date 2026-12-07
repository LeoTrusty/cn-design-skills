# Generic (vendor-neutral)

Default when no CI vendor is named.

- Split checks into **CRITICAL (fail-closed)** vs **WARN (advisory)**.
- Pin required checks to the **exact SHA** on a protected branch.
- Quarantine flakes before widening the CRITICAL set.
- Green pipeline ≠ production authorize — promotion ACL lives in env-promotion.
- When accelerating review, watch **rollback rate / incident rate** as guardrails.
