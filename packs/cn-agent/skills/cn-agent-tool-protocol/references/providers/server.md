# Server / hosted agent — tool protocol

## Defaults

- Tools run in a service you control; model never holds long-lived secrets.
- Prefer short-lived credentials injected by the host at execution time.
- Network tools: egress allowlist; block private IP ranges unless intended (SSRF).
- Remote MCP / HTTP tools: treat peer as an active participant; pin versions;
  timeout independently of model turn timeout.
- Persist receipts for mutating ops (billing, deploy, ticket create).
- Multi-tenant: bind every tool call to request tenant / principal; never trust
  tenant ids from model args alone.

## Stress notes

- Fan-out to many MCP servers → catalog bloat + latency; cache discovery carefully.
- Partial failure across tools → uncertain receipts + reconcile workflow.
