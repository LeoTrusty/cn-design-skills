---
name: cn-sw-orchestration
description: >
  This skill should be used when designing skillware multi-stage flow: AGENTS.md
  state machines, stage DAGs, continuation chains, stage-vs-pipeline modes,
  stop-after, input prechecks, retry caps. Orchestration files are not host agent
  persona packs. Use whenever this concern is active, even if they do not name
  `cn-sw-orchestration`.
---

# Orchestration

Own **how stages advance** — state machine / DAG / menu — not which host persona
files exist. Default is **stage mode** (run one stage, report next, stop).
Pipeline/continue is opt-in.

## When to reach for this

- Pipeline skillware with artifact handoffs.
- Continuation / resume / `--continue` / `--stop-after`.
- AGENTS.md or CoS menu as the workflow brain.
- Defining what “verified” means before handover.

## When NOT to

- Single-shot portable skill with no stages → routing + progressive load.
- Host `agents/*.md` projection → `cn-sw-host-adapter`.
- Checker rule content → `cn-sw-determinism-boundary`.
- Who grades quality → `cn-sw-authority-review` (orchestration **requires** both checker+verifier pass before next).

## Clarify first

- **Stage graph?** Linear, DAG (optional skips), or menu-driven?
- **Default mode?** Stage (safe) vs pipeline continuum.
- **Verified = ?** Usually checker green **and** verifier pass (or explicit waive).
- **Resume truth?** Checkpoint under artifact `.meta/`.
- **Retry budget?** Fix rounds before stop.
- **Irreversible steps?** Need explicit user yes (e.g. ship outside tree).

## The options

| Option | Pattern | Use when |
|--------|---------|----------|
| **AGENTS.md state machine** | Human-readable next step | Small fixed workflow |
| **Stage DAG + commands** | `/stage` entries + edges | Many stages; artifact handoff |
| **CoS / menu** | Setup + help + module roster | Platforms |
| **progress script next_phase** | Deterministic next | Script-owned cursor |

### Stage vs pipeline (required)

| Mode | When | After verified |
|------|------|----------------|
| **Stage (default)** | User invoked one stage | Report, name next entry, **stop** |
| **Pipeline** | Full run or `--continue` | Advance to next edge |
| **stop-after X** | Pipeline until X verified inclusive | Stop |

**Invariant:** an **unverified** stage never hands over.

### Before a stage starts

Check inputs (upstream artifacts). If missing: ask user, fall back to stated request **and say so in the artifact**, or stop — never silently invent upstream.

## Required design output

1. Stage list + next-edge table (incl. skip conditions).  
2. Default mode = stage; how to enter pipeline.  
3. Verified definition (ties to determinism + authority).  
4. Stop conditions list (≥ user stop, stop-after, retry exhausted, cannot produce, irreversible without yes).  
5. Resume/checkpoint rule.  
6. Retry/fix-round cap.

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Skip stage / missing upstream | Edge requires artifact ids; precheck |
| Infinite continue | retry cap + stop-after + human on irreversible |
| Resume after crash | checkpoint + idempotent stage entry |
| Fake verified | refuse advance without checker+verifier |
| Waive abuse | log waive in verification.md; still don’t auto-ship |

## How to apply

1. Draw DAG from artifact truth.  
2. Default stage mode; document continue/stop-after.  
3. Wire verified = checker ∧ verifier (or documented waive).  
4. Write stop conditions + retry cap.  
5. Pair authority for verifier; determinism for checker.  
6. Decision table + Stress.

## Dos and don'ts

**Do**
- Prefer stop and name next over silent continuum.
- Record fallbacks when upstream missing.
- Cap fix rounds.

**Don't**
- Don't advance on chat “looks good”.
- Don't equate orchestration files with host agents/ folders.
- Don't open full auto until checker covers critical edges.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Stages | Linear vs DAG |
| Fix rounds before stop | 2 is a common default |
| % edges with script gate | Continuum safety |
| Interrupt rate | Checkpoint necessity |

## Trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Stage default | Safer autonomy | Slower E2E | Continuum demanded **and** gates hold |
| Full auto continuum | Throughput | Fake-complete cascades | Coverage under critical stages |

## Related building blocks

- `cn-sw-artifact-truth` · `cn-sw-determinism-boundary` · `cn-sw-authority-review` · `cn-sw-progressive-load`

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
