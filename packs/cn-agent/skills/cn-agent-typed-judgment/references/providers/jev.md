# Jev / TypeSafe System One

## What it is

Jev answers **predeclared typed questions** over a `state` (`choice` / `score` /
`noul`) with calibrated probabilities and confidence. Recipes (`route`,
`tool-call-gate`, `verify`, …) wrap common harness jobs. SDK keys stay
**server-side**.

## Defaults for agents

- Tool gate: allowlist/hard-deny first; Jev only on grey-zone mutating calls;
  pass **real** tool name+args (not agent summaries).
- Triage / model route: `choice` + `minConfidence` → ready vs review.
- RAG: filter chunks / verify claim-vs-evidence before publish.
- Stop hook: CONTINUE vs HALT with reasons; host still checks done predicates.
- Pin `jev-x.y.z`; evaluate before bumping.
- Cost posture: input-metered judgments; multi-question per request.
  **Pricing and quotas change** — use the vendor models page / billing docs as
  source of truth; never bake list prices into product logic or pack defaults.

## Does not replace

- Permissions, sandbox, receipts, checkpoints, or streaming delivery.
- Exact money/date/ACL checks in application code.

## Integration sketch

```text
propose tool → deterministic deny/allow
  → (grey) Jev allow|ask|deny
  → HITL if ask
  → execute + receipt
```

## Pricing & versions

- Token/$ figures in blogs, wikis, or old distill notes are **snapshots**, not
  guarantees. Recheck TypeSafe / Jev official pricing before capacity planning.
- Pin model ids in config; treat "latest" as a deliberate upgrade with an eval gate.

## Final binding only (jev-mcp)

[jkudish/jev-mcp](https://github.com/jkudish/jev-mcp) is a mature **MCP tool
surface** over Jev (verify / decide / gate / screen / …). Treat it as an
**implementation adapter** for a settled design:

1. Design host contracts with `cn-agent-typed-judgment` (placement + thresholds).
2. When the design is stable, map each host call site → the matching MCP/API.
3. Still: allowlist + HITL + fail-closed live in the host; MCP ≠ trust.

**Out of scope for this pack:** do not expand cn-agent with a jev-mcp tool
encyclopedia, per-tool tutorials, or MCP install guides — keep that in product
repos / upstream README.
