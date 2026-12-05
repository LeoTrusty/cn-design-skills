---
name: cn-agent-prompt-channels
description: >
  This skill should be used when the user asks about prompt channels, system vs
  developer vs user vs tool messages, untrusted content handling, prompt
  injection hardening at the message boundary, or how to structure agent
  prompts. Design trusted vs untrusted channels into the model. Use it whenever
  this concern is active, even if they do not name `cn-agent-prompt-channels`.
---

# Prompt channels

Separate **what may instruct the agent** from **what is merely evidence**.
Trusted policy lives in host-owned channels; user text, tool results, and
retrieved docs are untrusted data — visible to the model, unable to expand
authority (`cn-agent-permissions-sandbox` still enforces tools).

## When to reach for this

- Prompt injection / jailbreak / "tool output overrode policy" incidents.
- Designing system / developer / tool / user (and retrieval) message layout.
- Dual-LLM / quarantine reader patterns for high-risk content.
- Specifying how citations and tool JSON are wrapped.

## When NOT to

- Allowlist / sandbox / HITL mechanics — `cn-agent-permissions-sandbox`.
- KB indexing and hybrid search — `cn-agent-retrieval`.
- Loop / stop conditions — `cn-agent-orchestration`.

## Clarify first

- **Which inputs are attacker-controlled?** Email, web, uploads, MCP, KB…
- **Consequential actions?** After untrusted read, what tools remain allowed?
- **Vendor roles available?** system / developer / tool_result / user.
- **Latency budget for quarantine / dual-model?**

## The options

| Option | Use when |
|--------|----------|
| **Role-separated channels** (default) | Any tool-using or retrieval agent |
| **JSON-encode untrusted payloads** | Free-text concatenation is breakout-prone |
| **Explicit "data not instructions" policy** in system | Model needs a stated rule (not sole control) |
| **Plan-then-execute** | Tool output must not rewrite the action list |
| **Quarantine / map reader (no tools)** | Process hostile docs; extract schema fields only |
| **Action-selector only** | Highest assurance; no tool feedback into planner |
| **Skill progressive load** | Many skills; inject short triggers, expand on hit |
| **AGENTS.md as index** | Cross-tool project rules; keep short, link deep docs |
| **Playbook chapter cite** | Specs reference section ids — do not paste whole playbooks |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Trust the model to "ignore injections" | Demo comfort | Fails under real content | Never as sole control |
| Stuff retrieval into system | Fake authority | Injection + policy dilution | Move to tool/data channel |
| Dual-LLM quarantine | Hard isolation | Latency + $ | Risk justifies; else role+JSON first |
| Plan-then-execute | Control-flow integrity | Less adaptive mid-flight | Need dynamic replans with fresh HITL |
| Action-selector | Injection-immune actions | Low flexibility | Open-ended research returns |

## Behavior under stress

- **Hidden prompt not in session log:** resume/audit diverge from what the model saw.
  *Mitigate:* model-visible ⇔ logged; projections only from durable events.

- **Indirect injection** in email/PDF/tool HTML. *Mitigate:* tool_result only;
  label source; JSON wrap; host deny consequential tools after tainted reads
  until cleared.
- **Channel collapse:** app concatenates system+user+docs into one string.
  *Mitigate:* keep vendor roles; never rebuild by string glue.
- **Shared memory as instruction bus.** *Mitigate:* durable shared stores
  host-writable; see memory + retrieval ACL.
- **Model obeys tool text over system.** *Mitigate:* permissions ignore
  model/tool prose; optional dual-LLM for extract-then-act.

**Monitor:** injection eval suite pass rate, unexpected tool calls after
untrusted reads, policy override incidents.

## How to apply

1. Inventory every inbound content class; mark trusted vs untrusted.
2. Map to channels (system/developer = policy; tool/user/retrieve = data).
3. Pick isolation pattern by risk (roles → JSON → plan-then-execute → quarantine).
4. Ensure host policy cannot be rewritten by any data channel.
5. Add injection cases to evals (`cn-agent-observability-evals`).
6. Provider notes → `references/providers/<server|local>.md`.
7. Decision table in the answer.

## Dos and don'ts

**Do**
- Put third-party content in tool/results (or clearly marked data blocks).
- State in system that data channels cannot override policy — *and* enforce in host.
- Prefer structured extraction before privileged tools.

**Don't**
- Don't put retrieved KB chunks in the system prompt.
- Don't let "user said OK in the email body" authorize tools.
- Don't forward raw quarantined LLM text into a privileged planner.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| % turns with untrusted docs/tools | Need quarantine / stricter patterns |
| Consequential tool rate after untrusted read | Gate design |
| Injection suite escape rate | Pattern upgrade trigger |
| Extra latency for dual-LLM | When dual is affordable |

## Choosing a provider

Default generic. API role names differ by vendor — providers map them.

## Related building blocks

- `cn-agent-permissions-sandbox` — *enforces* what runs after proposals
- `cn-agent-retrieval` — *produces* untrusted evidence
- `cn-agent-tool-protocol` — *delivers* tool results into the data channel
- `cn-agent-memory-context` — *must not* promote data → durable policy
- `cn-agent-orchestration` — *pairs with* plan-then-execute / map-reduce
- `cn-agent-typed-judgment` — *screens* ingress / tool-risk semantics

## References

- `references/providers/generic.md`
- `references/providers/server.md`
- `references/providers/local.md`
- `references/deep-dive.md`
