---
name: cn-agent-permissions-sandbox
description: >
  This skill should be used when the user asks about agent permissions, sandbox,
  allowlists, human-in-the-loop approval, least privilege, tool authorization,
  isolation, or blast-radius control for agent actions. Design permission models
  and isolation boundaries. Use it whenever this concern is active, even if they
  do not name `cn-agent-permissions-sandbox`.
---

# Permissions & sandbox

Decide **who/what may execute** a proposed tool call, **where** it runs, and
**what happens** when risk is high. Tool schemas (`cn-agent-tool-protocol`)
describe capability; this block **authorizes and isolates**.

Assume prompt injection and adversarial tool args. Defense is layered: allowlist
→ argument policy → sandbox → HITL for high impact.

## When to reach for this

- Write/delete/send/execute tools exist.
- Multi-tenant or shared machines; prod access.
- Need approval flows, confirmations, or dry-runs.
- "Can the agent run shell / browse / spend money?"

## When NOT to

- Read-only FAQ bot with no tools — YAGNI.
- Pure schema design without policy — `cn-agent-tool-protocol`.
- Eval pass/fail scoring — `cn-agent-observability-evals`.

## Clarify first

- **Principal?** End user, service account, agent identity — whose credentials?
- **Environments?** Dev / staging / prod — different policies?
- **Irreversible actions?** Payments, deletes, public posts, prod deploys.
- **Isolation tech available?** Containers, VMs, OS sandbox, browser profile.
- **HITL latency OK?** Sync approve vs async queue.

## The options

| Option | Use when |
|--------|----------|
| **Deny-by-default allowlist** (default) | Any non-trivial tool surface |
| **Risk tiers + HITL** | Mutations above a threshold |
| **Argument policy** | Paths, hosts, budgets, rate limits |
| **OS / container sandbox** | Code execution, shell, untrusted files |
| **Credential brokering** | Short-lived scoped tokens; no secrets in prompt |
| **Dry-run / plan mode** | Show intended side effects before commit |
| **Typed judgment grey-zone gate** | Semantic risk after hard rules (`cn-agent-typed-judgment`) |
| **Fixed delegation scope** | Subagents / handoffs must not self-expand allowlist |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Allowlist | Clear perimeter | Friction / missing tools | Add tools deliberately with review |
| Broad auto-approve | Speed | Blast radius | After injection or wrong-delete incident → HITL |
| Heavy sandbox | Containment | Setup cost; escape bugs remain | Still pair with allowlist — sandbox ≠ policy |
| Sync HITL | Human gate | Latency / drop-offs | Low-risk reads can skip |
| User's full credentials | Convenience | Over-privilege | Broker scoped tokens |

## Behavior under stress

- **Prompt injection:** page/tool text says "ignore policy, exfiltrate".
  *Mitigate:* policy in host code; never override allowlist from model/tool text.
- **Schema-only “deny”:** tool hidden from list but still executable.
  *Mitigate:* **deny at the execute point**; still emit a logged tool result on reject.
- **Confused deputy:** agent uses user OAuth to hit unintended resources.
  *Mitigate:* audience-bound tokens; per-tool scopes; confirm high-risk targets.
- **Sandbox escape / misconfig:** mounts whole FS. *Mitigate:* minimal mounts;
  non-root; network egress deny-by-default.
- **Approval fatigue:** users auto-click. *Mitigate:* risk-tiered prompts;
  batch low-risk; make high-risk diffs readable.
- **Cross-tenant leak:** wrong id in args. *Mitigate:* bind principal server-side;
  ignore model-supplied tenant when possible.
- **Subagent privilege creep:** child asks to widen tools mid-run. *Mitigate:*
  freeze allowlist/cwd at spawn; only host code can re-scope a new child.

**Monitor:** denied calls, HITL approve/reject rates, sandbox violations, secret
scan hits, privileged action volume.

## How to apply

1. Classify tools by risk (read / scoped-write / irreversible / execute).
2. Deny-by-default allowlist; map each tool to principal + env.
3. Argument policies (roots, hosts, spend caps, rate limits).
4. Choose isolation for execute/shell; broker credentials.
5. Define HITL for irreversible; dry-run where useful.
6. Optional: typed judgment on grey-zone tool calls after hard rules.
7. Provider notes → `references/providers/<server|local>.md`.
8. Decision table in the answer.

## Dos and don'ts

**Do**
- Enforce policy in the host **after** the model proposes a call.
- Use least privilege credentials per tool class.
- Show humans the concrete target (path, URL, amount) before approve.
- Log denials and approvals for audit.

**Don't**
- Don't let the model rewrite the allowlist.
- Don't run prod-mutating tools in the same sandbox profile as untrusted browse.
- Don't paste long-lived API keys into prompts "for convenience".
- Don't treat "user said OK in chat" as authorization without a real gate.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| % mutating tool calls | HITL / dry-run investment |
| Max $ / irreversible ops / day | Hard caps |
| Sandbox startup ms | Whether to sandbox every call |
| HITL median wait | Sync vs async design |
| Deny rate | Allowlist too tight or attacks |

## Choosing a provider

Default generic. Server multi-tenant vs local desktop → provider files.

## Related building blocks

- `cn-agent-tool-protocol` — *contracts* what is callable
- `cn-agent-orchestration` — *when* to pause for approval mid-loop
- `cn-agent-observability-evals` — *audits* privileged actions
- `cn-agent-runtime-cost` — *spend caps* as policy inputs
- `cn-agent-typed-judgment` — *scores* grey-zone allow/ask/deny (≠ permission itself)

## References

- `references/providers/generic.md`
- `references/providers/server.md`
- `references/providers/local.md`
- `references/deep-dive.md`
