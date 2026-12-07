---
name: cn-sw-runtime-surface
description: >
  This skill should be used when choosing skillware runtime surfaces: skills,
  commands, hooks, scripts/bin — what the product exposes to the host. Default
  excludes host agents/ folders. Use for surface maps, when hooks beat scripts,
  and host capability gaps. Use whenever this concern is active, even if they do
  not name `cn-sw-runtime-surface`.
---

# Runtime surface

Own **which knobs the delivered product exposes** at runtime. Default composition:
**skills + scripts**; add **commands** / **hooks** / **bin** when failure cost
demands. Host `agents/` is **not** a default first-class surface.

## When to reach for this

- Drawing the Surface map for a skillware design.
- Debating hooks vs prompt-only vs scripts-only.
- Temptation to add agents/subagents “because big repos have them”.
- Host matrix where Cursor/Claude differ on hooks.

## When NOT to

- Agent-app internals (tools/memory/sandbox) → `cn-agent-*`.
- Stage sequencing / continuation → `cn-sw-orchestration`.
- Independent review / verifier roles → `cn-sw-authority-review` (may use a second skill pass without host agents/).
- Where files land on disk → `cn-sw-host-adapter`.
- What the checker decides → `cn-sw-determinism-boundary`.

## Clarify first

- **What must the host invoke?** Skill load, slash command, hook gate, CLI bin?
- **Does the model ignore non-zero exits?** → hooks or documented degradation.
- **What is deterministic automation?** Evidence collect, schema check → scripts.
- **Why agents/?** Only if authority/orchestration **and** host require persona files — else skip.
- **Portability vs mechanical deny?** Hooks raise host lock-in.

## The options

| Option | Use when | Worsens |
|--------|----------|---------|
| **Skills only** | Portable knowledge; catalog + evals; no “complete” claims | Weak fake-complete defense |
| **Skills + scripts** | Evidence/gates without hook API | Needs shell permission |
| **+ commands** | Explicit stage entry / slash UX | Trigger duplication vs description |
| **+ hooks** | Must deny Write/Stop mechanically | Multi-host matrix; lock-in |
| **+ bin/CLI** | setup/status outside chat | Packaging complexity |
| **+ host agents/** | Rare: host-mandated persona roster | Collides with `cn-agent`; bloat |

**Default pick:** skills + scripts.  
**Add commands** when stages need explicit human-facing entry.  
**Add hooks** when ignore-exit-code or path policy is a real failure mode.  
**Add agents/** only after `cn-sw-authority-review` / orchestration justify — never “for show”.

### Surface map (required output shape)

| Surface | In v1? | Why / why not |
|---------|--------|---------------|
| skills | | |
| scripts | | |
| commands | | |
| hooks | | |
| bin | | |
| agents/ | **default no** | |

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Agent ignores script failure | Hooks on Stop + require checker green; else human |
| Host lacks hooks | Degrade: scripts + verifier + **document gap** in host matrix |
| Too many surfaces | Index-only entry; progressive load |
| Agents/ added “like ECC” | Remove unless isolation requirement written |
| Commands and description both fire | Routing Tier2; prefer one primary trigger style |

## How to apply

1. Start from failure cost (fake-complete? path escape?).  
2. Fill Surface map with defaults; justify each “yes”.  
3. Pair scripts with determinism table.  
4. If hooks: list events (PreToolUse Write, Stop, …) abstractly — project in host provider.  
5. Explicitly mark agents/ no unless justified.  
6. Hand path projection to `cn-sw-host-adapter`.  
7. Decision table + Stress.

## Dos and don'ts

**Do**
- Prefer portable skills+scripts until hooks are proven necessary.
- Document host capability gaps instead of pretending parity.
- Keep entry skill thin (`cn-sw-progressive-load`).

**Don't**
- Don't default-on host agents/ folders.
- Don't use hooks as a substitute for a missing checker.
- Don't ship five surfaces on day one for a three-file skill.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Hosts in v1 | ≥3 → generate adapters; minimize hook dependence |
| Observed ignore-exit incidents | Drives hooks |
| Skill count | Drives commands vs description routing |
| Setup frequency | Drives bin/CLI |

## Trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Skills+scripts, no hooks | Portable gates | Cannot intercept Stop | Fake-complete survives because exit codes ignored |
| Add hooks | Mechanical deny | Host matrix explodes | Only one hook-capable host in v1 |
| Skip host agents/ | Clear vs cn-agent | Weaker persona menu UX | Host requires agents files *and* isolation needed |

## Choosing a provider

Read `references/providers/<host>.md`; start with `generic.md`.

## Related building blocks

- `cn-sw-determinism-boundary` — *defines* what scripts/hooks veto
- `cn-sw-orchestration` — *uses* commands/stages
- `cn-sw-host-adapter` — *projects* surfaces
- `cn-sw-authority-review` — *may* justify verifier isolation without agents/
- `cn-sw-progressive-load` — *keeps* entry thin

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
- `references/providers/claude-code.md`
- `references/providers/cursor.md`
