---
name: cn-sw-progressive-load
description: >
  This skill should be used when designing skillware progressive disclosure:
  short entry SKILL.md, references on demand, phase-gated loading, line budgets,
  index-only orchestrators, scripts-over-inline for context cost. Prevent context
  bloat. Use whenever this concern is active, even if they do not name
  `cn-sw-progressive-load`.
---

# Progressive load

Own **what enters context when** — entry stays short; depth stays in references;
phases open only the active branch. Discovery/routing SoT is elsewhere.

## When to reach for this

- Skill bodies past ~500 lines / ~1500–2000 words targets.
- Pipeline / orchestrator roots that dump every role prompt up front.
- Catalog companions with optional-depth vs must-read refs.
- Context overflow or agents skipping required references.

## When NOT to

- Routing SoT / triggers / install groups → `cn-sw-routing-catalog`.
- Which surfaces exist (hooks/agents) → `cn-sw-runtime-surface`.
- Stage advance / verified handoff rules → `cn-sw-orchestration`
  (this block only opens the **files** for the active stage).

## Clarify first

- **Entry budget?** Hard line/word cap (default heuristic ≈500 lines for SKILL.md).
- **Three-layer disclosure?** name+description always → selected SKILL → stage refs.
- **Phase gates?** Which reference paths open per stage / branch.
- **Must-read vs optional?** Table in SKILL — do not inline bodies.
- **Scripts vs inline?** Prefer executable scripts (near-zero skill context) over
  pasting large code into SKILL.

## The options

| Option | Use when |
|--------|----------|
| **Index-only entry** | Orchestrator / pipeline root — invariants + entry table + "What to read when" |
| **SKILL + references table** | Component skills with deep-dive / providers |
| **Phase-gated facilitate** | Branching workflows; load finalize refs only at `next_phase` |
| **Hard line lint in CI** | Enforce budget (Tier1) |
| **Scripts-over-inline** | Non-trivial executable logic |

### Progressive disclosure layers (required mental model)

1. **Always visible** — `name` + `description` (routing surface).  
2. **On select** — SKILL.md body (thin).  
3. **On phase / need** — `references/*` **one level deep** (no doc→doc→doc chains).

Supporting files: split when a reference exceeds ~100 lines **and** is not always needed.

### Index-only orchestrator pattern

Entry SKILL contains:

- Product invariants (class, veto stance, surface defaults).
- Stage / command entry table.
- **"What to read when"** map → paths under `references/` or `commands/`.

Stage procedures live in those paths — not in the entry body.

### Phase gate

When a stage starts: open **only** that stage's reference set.  
Do not preload sibling stages "just in case". Finalize / next_phase materials wait
until orchestration says the phase is current.

## Required design output

1. Entry budget number + CI lint owner (usually Tier1).  
2. References table (path → when to read → required?).  
3. Phase→refs map for pipelines.  
4. Decision: index-only vs thin SKILL+refs.  
5. Scripts list that replaced inlined blobs (if any).

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Context overflow | Cut entry; push to refs; scripts-over-inline |
| Agent skips required ref | Checker that cited paths were used / sections present; or Stress in authority |
| Ref→ref→ref chains | Flatten to one-level; index table is SoT |
| Every role prompt in entry | Index-only + phase gate |
| Monolith "simpler" | Pivot only if ≤1 stage and never overflows |

## Trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Aggressive split | Context headroom | More file hops | Agents skip required refs — add read/use checker |
| Monolithic SKILL | Simple authoring | Blowups | First host context overflow or >budget lint |
| Index-only root | Pipeline clarity | Feels "empty" | Solo portable skill with no stages |

## How to apply

1. Measure entry size; set budget.  
2. Extract deep-dive / providers / stage playbooks to references.  
3. For pipelines: index-only + phase→refs map.  
4. Prefer scripts for executable bulk.  
5. Wire Tier1 line lint; Decision + Stress.

## Dos and don'ts

**Do**
- Keep references one level deep from SKILL.
- Gate finalize/depth refs behind phase or user ask.
- Document "What to read when" in the entry.

**Don't**
- Don't preload all companions "for completeness".
- Don't put procedure encyclopedias in entry SKILL.
- Don't confuse progressive load with routing SoT.

## Related

- `cn-sw-routing-catalog` · `cn-sw-verification-stack` · `cn-sw-orchestration`
- `cn-sw-artifact-truth` (summary-first artifacts pair well)

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
