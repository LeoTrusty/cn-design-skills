# Deep dive — tool protocol

## Selection vs execution

Models **propose** tool calls; hosts **decide** whether and how to run them.
Collapsing those into one "auto-execute whatever the model says" path is the
root of many agent incidents.

## Schema is not enough

JSON Schema catches type errors. Semantic checks catch policy errors:

- Path within workspace / allowed prefixes
- URL host allowlist / no link-local
- Object ids belonging to the authenticated tenant
- Enum of environments (prod vs staging)

## Delivery semantics

| Class | Example | Retry |
|-------|---------|-------|
| Idempotent read | get_file, search | Safe with backoff |
| Idempotent write | put with known key / If-Match | Safe with same op_id |
| Non-idempotent | send_email, charge | Need op_id + dedupe store |
| Best-effort | notify | Document loss tolerance |

## Receipts

Minimum useful receipt:

```text
tool | args_digest | op_id | status | truncated? | side_effects | duration_ms | error_code?
```

Uncertain = host cannot confirm commit (timeout after send). Next turn must
reconcile before inventing a new write.

## MCP note

MCP standardizes discovery and call transport. Trust, sandbox, and allowlists
remain host policy. Connecting a server expands the attack and capability
surface — treat it like installing a plugin, not like reading a doc.

## Programmatic tool calling (code-mode)

When the model must chain many **deterministic** tool hops, expose a typed SDK
inside a sandbox and a single `run_code`-style entry. Intermediate prints stay
in the runtime; only the final return re-enters the model context. Scheduler
still classifies side effects (exclusive vs parallel). Cancel stops pending
calls but cannot undo effects already issued — pair with OS/container sandbox.

Use when: multi-hop fetch/transform with large intermediates. Avoid when: one
or two calls, or irreversible mutations (prefer ordinary FC + HITL).

