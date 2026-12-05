# Generic — tool protocol

## Defaults

- Treat every tool as untrusted until validated.
- Prefer task-shaped tools over shell/browser unless the domain needs them.
- Schema: typed args, required fields, max lengths, reject unknown keys.
- Executor does semantic validation after JSON Schema (paths, URLs, tenant ids).
- Receipts for mutating tools: `status` (ok | error | truncated | uncertain),
  `op_id`, side-effect summary, timing.
- Cap tool results; mark truncation explicitly for the model.
- Never put the allowlist only in prose tool descriptions.

## Anti-patterns

- "Connected MCP server" as a security decision.
- Returning full file/log dumps into the next turn.
- Retrying POST/send/delete without idempotency keys.
- One mega-tool that can do anything with a free-form string.
