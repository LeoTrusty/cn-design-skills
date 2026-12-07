---
name: cn-sw-artifact-truth
description: >
  This skill should be used when designing skillware work-product truth sources:
  artifact roots, schemas, DAGs, summary-first markdown, template priority,
  checkpoints, kind labels when co-located with overlays, and upgrade non-wipe
  guarantees. Not install-state or custom overlays. Use whenever this concern is
  active, even if they do not name `cn-sw-artifact-truth`.
---

# Artifact truth

Own **work products on disk** that prove progress — not chat, not install-state
or custom overlay trees. Disk artifacts are progress; transcripts are not a handoff.

## When to reach for this

- Multi-stage pipelines writing prd/architecture/tasks/reports.
- Resume/checkpoint design after interrupt.
- Separating `_output/` from `_runtime/` / `custom/`.
- Defining per-stage required files and edges.

## When NOT to

- Install-state scripts, `config.toml`, `custom/*.toml` → `cn-sw-config-overlay`.
- Checker rule authorship details → `cn-sw-determinism-boundary` (consumes this DAG).
- Stage ordering / stop-after → `cn-sw-orchestration`.

## Clarify first

- **Artifact root?** Feature-scoped (`.pipe/<feature>/`) vs initiative tree (`_output/`).
- **DAG?** Required files per stage; upstream edges.
- **Kinds in same tree?** If overlay/checkpoint share a parent, label `kind: artifact|overlay|checkpoint`.
- **Template priority?** Project templates override shipped templates.
- **Git policy?** Commit, gitignore, or hybrid (often commit planning artifacts; ignore huge evidence blobs).
- **Language?** Artifact language follows user/lang flag — checker may enforce later.

## The options

| Option | Pattern | Use when |
|--------|---------|----------|
| **Feature-scoped dir** | `.pipe/<feature>/` + per-stage files | Product pipelines (boss-like) |
| **Initiative output tree** | `_output/` **separate** from `_runtime/` | Platforms with many initiatives (BMAD-like) |
| **Evidence blobs** | video + manifest + report | Empirical verification (rstack-like) |
| **Doc-as-state markers** | open/closed markers in docs | Facilitation flows; still need a root |

### Markdown artifact norms (when applicable)

- **Summary-first:** first `##` is Summary/摘要 (3–5 bullets) so downstream stages can skim.
- **Write tool to root** — not “paste in chat as done”.
- **Template order:** project `.pipe/templates/` (or equiv.) → shipped `templates/` → then fill.

## Required design output

1. Root path + naming scheme.  
2. Artifact DAG: `id | path | produced_by_stage | requires | kind`.  
3. Checkpoint location + resume rule (idempotent stage entry).  
4. Template priority.  
5. **Upgrade policy:** skill update MUST NOT delete this tree.  
6. What checker will require (hand to determinism).

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Chat-only “handoff” | Refuse stage advance without paths |
| Update deletes output | Separate root; packaging/setup never `rm -rf` output |
| Overlay file mistaken for artifact | `kind` column; prefer separate roots |
| Resume after crash | `.meta/resume.json` (checkpoint) + idempotent writers |
| Downstream token blowup | Summary-first + progressive read |
| Wrong template | Project template wins; document lookup order |

## How to apply

1. Choose root pattern (feature vs initiative).  
2. List stages → required outputs → edges.  
3. Mark kinds if co-located.  
4. Define templates + summary-first policy.  
5. Define checkpoint/resume.  
6. Pass path contracts to `cn-sw-determinism-boundary`.  
7. Decision table + Stress.

## Dos and don'ts

**Do**
- Treat missing file as incomplete stage.
- Keep output durable across skill upgrades.
- Make DAG edges explicit (prd before architecture).

**Don't**
- Don't store team customize files only under the feature artifact dir without `kind`.
- Don't use install-state (`_runtime/`) as the planning output dump.
- Don't claim complete when only JSON stubs or empty files exist.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Stages in DAG | Drives feature-dir vs flat |
| Artifact size / media | Gitignore vs LFS vs external evidence |
| Downstream agents | Summary-first payoff |
| Interrupt rate | Checkpoint necessity |

## Choosing a provider

Generic first. Host does not change DAG semantics — only path projection (`cn-sw-host-adapter`).

## Related building blocks

- `cn-sw-config-overlay` — *owns* layers 1–2; *forbids* wiping layer 3
- `cn-sw-determinism-boundary` — *checks* required rows
- `cn-sw-orchestration` — *advances* along edges
- `cn-sw-progressive-load` — *reads* summary before body

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
