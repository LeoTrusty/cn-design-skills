# Generic — permissions & sandbox

## Defaults

- Deny by default; explicit allowlist of tools per agent role.
- Risk tiers: L0 read → auto; L1 scoped write → soft confirm or rate limit;
  L2 irreversible / execute → HITL or dual control.
- Policy engine is host code; model output cannot expand permissions.
- Argument checks independent of the LLM (path roots, URL allowlist, spend).
- Prefer dry-run / plan for L2 when the domain supports it.
- Audit: who approved what, with target identity.

## Anti-patterns

- "The system prompt says not to delete prod" as the only control.
- One API key with god-mode for all tools.
- Auto-approving because HITL is annoying.
