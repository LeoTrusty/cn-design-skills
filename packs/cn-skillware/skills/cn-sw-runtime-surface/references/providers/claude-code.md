# Runtime surface — Claude Code

| Surface | Path / mechanism | Notes |
|---------|------------------|-------|
| skills | `.claude/skills/` or plugin skills | Primary |
| commands | `.claude/commands/` | Slash |
| hooks | `.claude/hooks` / hooks.json | Strong mechanical gates |
| agents | `.claude/agents/` | Only if justified — not default architecture |
| plugins | marketplace plugin | Packaging channel |

Prefer hooks here when fake-complete cost is high; still keep script checkers as SoT.
