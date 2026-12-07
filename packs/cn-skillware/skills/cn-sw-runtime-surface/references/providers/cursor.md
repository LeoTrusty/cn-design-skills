# Runtime surface — Cursor

| Surface | Path / mechanism | Notes |
|---------|------------------|-------|
| skills | `.cursor/skills/` / plugin | Primary |
| commands | `.cursor/commands/` or rules | Slash/command files |
| hooks | Limited vs Claude | Do not assume Stop/Write intercept parity |
| agents | Cursor agents/Task | Adapter detail; not default skillware surface |

If hooks are weak, lean harder on scripts + independent verifier passes.
