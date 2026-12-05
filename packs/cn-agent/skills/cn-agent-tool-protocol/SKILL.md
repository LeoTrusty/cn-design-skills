---
name: cn-agent-tool-protocol
description: >
  This skill should be used when the user asks about tool protocol, MCP tools,
  function calling contract, tool schema, tool idempotency, tool receipts, or
  adapter boundaries for agent tools. Define tool contracts, delivery guarantees,
  and adapter boundaries (incl. MCP-style). Use it whenever this concern is
  active, even if they do not name `cn-agent-tool-protocol`.
---

# Tool protocol

Define **what the model may request** and **what the host actually executes**:
schemas, side effects, validation, delivery semantics, and receipts. MCP (or
vendor function-calling) standardizes *discovery and call shape* — not trust.

Authorization and sandbox live in `cn-agent-permissions-sandbox`; this block owns
the **contract** at the tool boundary.

## When to reach for this

- Designing tool catalogs, JSON schemas, read vs write split.
- MCP / function-calling adapters; idempotency; timeouts; result truncation.
- Separating selection (model) from execution (host).

## When NOT to

- Policy "who may call" / OS sandbox — `cn-agent-permissions-sandbox`.
- Which agent loop / planner — `cn-agent-orchestration`.
- No tools yet (chat-only) — YAGNI.

## Clarify first

- **Side effects?** Read, write, delete, send, execute — label each tool.
- **Idempotency?** Safe to retry? Need client-generated operation ids?
- **Blast radius if args are adversarial?** Narrower than host identity?
- **Latency / output size budgets?** Cap tokens returned to the model.
- **Host vs remote tool?** In-process, MCP server, or HTTP adapter?

## The options

| Option | Use when |
|--------|----------|
| **Task-shaped tools** (default) | Clear verbs with typed args; preferred over raw shell |
| **Broad runtime tools** (shell/browser) | Escape hatch; heavy policy cost |
| **Read-only tools first** | Diagnosis without mutation authority |
| **MCP adapter layer** | Multi-server discovery; host still owns allowlist |
| **Receipt-rich results** | Need audit, reconcile, truncated/uncertain outcomes |
| **Catalog shaping** (subset / retrieve-tool / meta-describe) | Dozens–hundreds of tools; selection error high |
| **Rule route + FC hybrid** | Stable high-frequency intents + open-ended tasks |
| **Progressive disclosure** | Name directory → describe/schema → execute |
| **Programmatic / code-mode tools** | Many deterministic tool hops; return only final summary |
| **Barrier vs rolling pool** | Mixed exclusive vs parallel-safe tools in one step |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Task-shaped | Inspectable policy; typed args | More tools to maintain | Domain needs open-ended host actions → guarded shell |
| Broad shell | Flexibility | Hard to authorize; injection surface | Split into task tools as patterns stabilize |
| Read/write split | Safer default loops | Extra round-trips | Combined transaction must be atomic |
| MCP adapter | Shared protocol | Peer is active; capability ≠ trust | Single in-process catalog is enough |
| Receipts | Audit + reconcile | Verbosity / tokens | Pure ephemeral reads with no audit need |
| Full catalog every turn | Model sees everything | Token waste; selection errors | Shape catalog when >~20 tools |
| Rules-only routing | Cheap/stable | Misses novel params | Add FC for open tasks; FC-fail → rules |
| Code-mode / PTC | Cuts loop tax on multi-tool scripts | Harder to authorize; weak on irreversible | Few calls or L2 tools → plain FC |
| Parallel tool pool | Wall-clock | Race / order bugs | Barrier exclusive tools; commit results in call order |

## Behavior under stress

- **Tool loops:** model retries failing tools forever. *Mitigate:* attempt caps,
  backoff, circuit after N identical failures (`cn-agent-orchestration`).
- **Schema injection / over-broad args:** path traversal, URL SSRF. *Mitigate:*
  strict schema + **semantic** validation in executor (canonicalize paths,
  allowlists) — never trust model JSON.
- **Huge tool output:** blows context. *Mitigate:* hard byte/token caps; mark
  truncation in the receipt.
- **Lost response after commit:** write succeeded, model saw error. *Mitigate:*
  idempotent ops + receipts with committed/uncertain; reconcile before retry.
- **Prompt injection via tool output:** untrusted content steers next steps.
  *Mitigate:* label sources; sanitize; don't treat tool text as system policy.
- **Huge catalogs / wrong tool:** model picks overlapping or unused tools.
  *Mitigate:* inject only scene subsets; vector-retrieve tool defs; meta
  `describe_tool`; merge overlaps; corrective observations on miss.
- **Code-mode abort mid-program:** unfinished calls cancel; **emitted side effects
  stay**. *Mitigate:* sandbox; avoid code-mode for irreversible ops.

**Monitor:** tool error rate, p95 latency, retries/loop count, truncation rate,
schema-validation rejects.

## How to apply

1. Inventory capabilities as **smallest actions** with side-effect labels.
2. Write schemas: required fields, enums, max lengths, reject unknown keys.
3. Define delivery: timeout, retry class (idempotent vs not), receipt fields.
   Prefer pre-execute → execute → post-execute hooks (auth / run / rewrite).
   Log the tool intent **before** execute; denials still yield a model-visible result.
4. Cap and label outputs; reserve context budget (`cn-agent-runtime-cost`).
5. Hand risky mutations to permissions/HITL (`cn-agent-permissions-sandbox`).
6. Platform → `references/providers/<server|local>.md`.
7. Decision table in the answer.

## Dos and don'ts

**Do**
- Validate twice: schema then semantic (path/URL/tenant/object).
- Separate selection → authorization → execution → receipt.
- Document side effects and risk level on every tool.
- Write JD-style descriptions: what / when / when-not; semantic param names.
- Prefer structured errors the model can branch on.

**Don't**
- Don't equate "MCP connected" with "safe".
- Don't put authorization only in the tool description prompt.
- Don't return unbounded logs/files into the context window.
- Don't retry non-idempotent writes without an operation id.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Tool count in prompt | Schema token cost; catalog size |
| p95 tool latency | Loop design; parallel vs serial |
| Max result tokens | Truncation / paging |
| Retry budget | Loop amplification |
| Side-effect class mix | How many need HITL |

## Choosing a provider

Default generic. Named host class → `server.md` or `local.md`.

## Related building blocks

- `cn-agent-permissions-sandbox` — *authorizes & isolates* execution
- `cn-agent-orchestration` — *schedules* tool loops / caps
- `cn-agent-runtime-cost` — *budgets* schema + result tokens
- `cn-agent-observability-evals` — *traces* tool calls & receipts

## References

- `references/providers/generic.md`
- `references/providers/server.md`
- `references/providers/local.md`
- `references/providers/dsh.md`
- `references/deep-dive.md`
