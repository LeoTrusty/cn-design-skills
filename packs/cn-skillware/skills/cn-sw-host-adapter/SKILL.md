---
name: cn-sw-host-adapter
description: >
  This skill should be used when projecting one skillware logical product onto
  host paths: `.claude/`, `.cursor/`, commands, hooks, plugin.json — adapters
  only; config semantics stay in cn-sw-config-overlay. Document capability gaps;
  host agents files are adapter detail, not default architecture. Use whenever
  this concern is active, even if they do not name `cn-sw-host-adapter`.
---

# Host adapter

Own **where the same logical surfaces land on each host** — projection, not
product semantics. Prefer documenting **gaps** over fake parity.

## When to reach for this

- Multi-host support (Claude Code / Cursor / Codex / …).
- Mapping skills/commands/hooks/bin paths.
- Host requires `agents/*.md` for personas — record as constraint, don’t rewrite architecture defaults.

## When NOT to

- Whether agents are architecturally required → runtime-surface / authority (default **no**).
- Overlay merge / customize keys → `cn-sw-config-overlay`.
- Which surfaces exist logically → `cn-sw-runtime-surface`.

## Clarify first

- **Hosts in scope for v1?**
- **Capability per host?** hooks? slash commands? plugins? subagents?
- **Hand-maintain vs generate** adapters from SoT?
- **Lowest-common surface** acceptable?

## The options

| Option | Use when |
|--------|----------|
| **Hand-maintained per host** | 1–2 hosts |
| **Generate adapters from SoT** | ≥3 hosts or frequent drift |
| **Lowest-common surface** | Max portability; scripts>hooks |

## Required design output — Host matrix

| Surface | Logical | Host A | Host B | Gap / degrade |
|---------|---------|--------|--------|---------------|
| skills | package skills | … | … | |
| commands | stage cmds | … | … | |
| hooks | Stop/Write | … | N/A? | script+verifier |
| bin/setup | setup/status | … | … | |
| agents/ | optional personas | omit / path | omit | not default |

Every **N/A** must name a degrade path (usually scripts + verifier + human).

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Assumed hook parity | Gap column + degrade |
| Drifted hand copies | Generate from SoT; Tier1 path check |
| agents/ sneaks into generic design | Keep only in matrix notes |
| Third host added | Switch to generator |

## How to apply

1. Freeze logical surface list from runtime-surface.  
2. Fill matrix per host; mark gaps.  
3. Choose hand vs generate.  
4. Align packaging install commands.  
5. Decision table + Stress.

## Dos and don'ts

**Do**
- Keep `_runtime/` / overlay semantics host-agnostic when possible.  
- Degrade honestly when hooks missing.

**Don't**
- Don't invent hooks that the host cannot run.  
- Don't make agents/ a generic requirement because one host likes them.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Host count | ≥3 → generate |
| Surfaces with gaps | Drives LCM design |
| Manual sync incidents | Generator ROI |

## Related building blocks

- `cn-sw-runtime-surface` · `cn-sw-packaging-release` · `cn-sw-config-overlay` · `cn-sw-determinism-boundary`

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
- `references/providers/claude-code.md`
- `references/providers/cursor.md`
- `references/providers/codex.md`
