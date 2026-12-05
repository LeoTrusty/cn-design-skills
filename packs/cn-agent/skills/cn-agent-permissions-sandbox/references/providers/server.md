# Server / hosted — permissions & sandbox

## Defaults

- Agent identity ≠ end-user identity; map both; prefer user-delegated scopes.
- Per-tenant policy packs; never share sandboxes across tenants.
- Execute tools in ephemeral containers/VMs; no host Docker socket mounts.
- Egress: deny by default; allowlist domains for tools that need network.
- Secrets from a vault / KMS at execution; inject env; scrub from logs.
- Prod tools behind stronger HITL + change windows.

## Stress notes

- SSRF via fetch tools — block link-local / metadata IPs.
- Async HITL: expire pending approvals; don't execute stale plans.

## Shared stores

- Org/assistant shared memory and shared KB paths: agent write deny-by-default;
  application/host writers only (prompt-injection via shared state).
- Sandbox lifecycle scope (thread vs assistant) pairs with `cn-agent-run-lifecycle`.

## Deploy notes

- End-user auth ≠ operator RBAC for deploying agents.
- Credential brokering + optional sandbox auth proxy for egress.
- Filesystem/shell on the agent host in production is a misconfig — sandbox only.
- Pair grey-zone semantic gates with `cn-agent-typed-judgment` after hard rules.
