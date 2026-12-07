---
name: cn-sw-requirements-scoping
description: >
  This skill should be used when scoping a skillware product: single skill vs
  multi-stage pipeline vs platform, failure cost, authority boundaries, or
  "do we need hooks/scripts/artifacts at all". Decide product shape before
  surface design. Use whenever this concern is active, even if they do not name
  `cn-sw-requirements-scoping`.
---

# Skillware requirements scoping

Decide **what kind of skillware product** this is and **what failure must never
look like success** — before picking folders or writing SKILL.md prose.
Climbing rungs later is `cn-sw-scaling-evolution`; here pick the **start**.

## When to reach for this

- Greenfield skillware / harness product intent.
- Debating "just one SKILL.md" vs ECC/boss/BMAD-scale system.
- Naming blast radius: fake-complete, wrong skill fires, upgrade wipes user config.

## When NOT to

- Only need a throwaway demo SKILL shell → external `skill-creator` (not this pack).
- Designing agent-app tool/memory/permissions → `cn-agent-*`.
- Planning a business-code change with agents → `cn-ai-dev-*`.
- Already scoped; now choosing surfaces/gates → hand off to owning blocks.

## Clarify first

- **Product class?** Single portable skill | pipeline (stage DAG) | platform (modules + setup + overlay).
- **Failure cost?** Fake-complete / wrong routing / config loss / context blowup / self-graded quality.
- **Who installs?** Solo author, team, marketplace users, multi-host?
- **Must survive upgrade?** Custom overlays? Work artifacts?
- **Authority?** Author may self-ship, or independent verifier required?

## Method

1. Pick **one primary class** (single / pipeline / platform). Mixed intent → order phases, do not mush.  
2. Write **named OOS** (e.g. no host agents by default; no skill-creator as architecture; no product JTBD).  
3. List **MVP capabilities 2–4** (e.g. stage artifacts + checker script + one host).  
4. Map **install→run→upgrade** with empty / error / deny.  
5. Bind each high-cost failure to a **script-deniable or independent-review** shape (detail later in determinism/authority).  
6. Hand off class to `cn-sw-runtime-surface` + `cn-sw-determinism-boundary`; watch climb signals via `cn-sw-scaling-evolution`.

### Failure → veto shape (scoping contract)

| Failure class | Must be deniable by | Not enough |
|---------------|---------------------|------------|
| Fake stage complete | Script / hook checker | Chat "done" |
| Wrong skill fire | Routing + Tier2 (if multi-skill) | Hope |
| Upgrade wipes custom | Overlay lane survives update | "users should backup" |
| Context blowup | Progressive budget (if body large) | Bigger model |
| Self-graded quality | Independent verifier after checker | Author LGTM |

If a failure class is in-scope but has **no** veto shape → scoping incomplete.

## Required design output

| Field | Example |
|-------|---------|
| Primary class | pipeline |
| Failure that must be script-deniable | "stage done" without required files |
| MVP 2–4 | artifacts + checker + continuation + Cursor+Claude |
| Named OOS | no day-1 marketplace; no host agents tree; no skill-creator mother template |
| Journey | install empty→setup; run error→checker red; upgrade deny→migrate fail |
| Start rung | 2 (pipeline); watch signals for climb |

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| "Just write one SKILL.md" | Keep class=pipeline/platform; OOS skill-creator; Pivot only for toy |
| Stakeholders demand platform day-1 | Class may be pipeline; platform is climb (`scaling-evolution`) |
| OOS empty | Force ≥2 named OOS lines |
| Failure list without veto | Refuse to close Clarify |

## Trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Pipeline start | Deliverable stages | More surface than toy | Truly single-shot portable |
| Platform start | Governance story | Setup tax | No multi-team/host signal — demote |
| Strict OOS vs skill-creator | Protects architecture | Slower hello-world | Toy-only failure cost |

## Related

- `cn-sw-runtime-surface` · `cn-sw-determinism-boundary` · `cn-sw-scaling-evolution`
- `cn-skillware-design`

## References

- `references/deep-dive.md` (optional detail)
