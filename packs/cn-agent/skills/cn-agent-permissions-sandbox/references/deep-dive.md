# Deep dive — permissions & sandbox

## Layers

```text
propose (model)
  → allowlist (tool name)
  → argument policy (semantic)
  → risk tier (HITL / dry-run?)
  → sandbox / credentials
  → execute
  → receipt + audit
```

Skipping a layer because "we trust the model" fails under injection.

## Risk tier examples

| Tier | Examples | Gate |
|------|----------|------|
| L0 | read file, search, lint | Auto if allowlisted |
| L1 | edit in workspace, create draft ticket | Soft confirm or undoable |
| L2 | delete, prod deploy, pay, email send | HITL + clear target |
| L3 | unrestricted shell, install software | Rare; dual control |

## HITL UX

Show: tool name, concrete target, diff/summary, blast radius, undoability.
Avoid: opaque JSON dumps that humans rubber-stamp.

## Sandbox limits

Sandbox contains accidents and many exploits; it does not choose *which*
business action is allowed. Pair with allowlist + argument policy always.
