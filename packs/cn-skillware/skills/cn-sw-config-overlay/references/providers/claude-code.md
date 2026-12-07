# Config overlay — Claude Code

- Project install-state usually lives in repo root dirs (`_bmad/`-style), not only under `.claude/`.
- `.claude/` holds skills/commands/hooks projections (`cn-sw-host-adapter`).
- Keep custom overlays outside skill trees so `skills update` cannot clobber them.
