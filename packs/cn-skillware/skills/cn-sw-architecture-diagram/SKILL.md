---
name: cn-sw-architecture-diagram
description: >
  This skill should be used when rendering skillware architecture diagrams:
  runtime surface layers, artifact DAG, determinism gates, config three-layer
  map, host matrix. Draw only settled decisions. Use whenever this concern is
  active, even if they do not name `cn-sw-architecture-diagram`.
---

# Skillware architecture diagram

Render **settled** skillware structure — surfaces, gates, artifacts, config
layers, hosts — after Compose decisions exist. Diagrams must not invent
architecture or promote host `agents/` by default.

## When to reach for this

- Design doc needs a single picture for stakeholders.
- Explaining install-state vs custom vs output paths.
- Host matrix / gap footnotes for adapters.

## When NOT to

- Before Surface / Determinism / Config / Artifact decisions exist — diagram would invent architecture.
- As a substitute for Decision tables — pictures illustrate; tables decide.
- Drawing agent persona org charts as if they were the product architecture.

## Clarify first

- **Which settled slices?** Surface · Gate · Disk lanes · Host matrix · Stage DAG (pick ≤4 panes).
- **Audience?** Implementers (paths) vs sponsors (lanes) — adjust labels, not invent nodes.
- **Agents in scope?** Only if `cn-sw-runtime-surface` / authority already said yes.

## How to apply

Prefer Mermaid (or pack ASCII) with **labeled** lanes:

1. **Surface box** — skills / commands / hooks / scripts (omit agents unless settled).  
2. **Gate lane** — checker → verifier → human (never "LLM done").  
3. **Disk lanes** — install-state | overlay | artifacts (three labels mandatory if config block ran).  
4. **Host matrix footnote** — capability gaps (e.g. hooks N/A → script+verifier).  
5. Optional **stage DAG** — edges = artifact ids; mark unverified as non-edges.

### Minimal Mermaid skeleton

```mermaid
flowchart TB
  subgraph surface [Runtime surface]
    skills[skills]
    cmds[commands]
    scripts[scripts]
    hooks[hooks optional]
  end
  subgraph gates [Determinism]
    checker[checker script]
    verifier[verifier]
    human[human]
  end
  subgraph disk [Disk lanes]
    install[install-state]
    overlay[custom overlay]
    arts[artifacts]
  end
  skills --> checker
  scripts --> checker
  hooks -.-> checker
  checker --> verifier --> human
  checker --> arts
  overlay --> install
```

## Required design output

- One diagram (or pane set) reflecting **only** Decision-table rows already written.
- Caption listing owning `cn-sw-*` blocks.
- Explicit "not shown: agents/" when omitted on purpose.

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Diagram adds new components | Delete; fix Decision first |
| Agents drawn as mandatory boxes | Remove unless runtime Decision says yes |
| Config/artifact collapsed to one folder | Force three disk labels |
| Pretty picture without gates | Add checker→verifier lane or refuse to ship diagram |

## Trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Single overview diagram | Shared mental model | Omits detail | Implementers need path-level panes |
| Multi-pane (surface/disk/host) | Precision | Doc length | Audience is sponsors only |

## Related

- `cn-skillware-design` and composed `cn-sw-*` blocks
- Especially `cn-sw-runtime-surface` · `cn-sw-determinism-boundary` ·
  `cn-sw-config-overlay` · `cn-sw-artifact-truth` · `cn-sw-host-adapter`

## References

- `references/deep-dive.md`
