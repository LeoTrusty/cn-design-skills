# Architecture diagram — deep dive

## Pane recipes

| Pane | Must show | Must not invent |
|------|-----------|-----------------|
| Surface | skills/commands/scripts; hooks if decided | agents/ unless Decision yes |
| Gates | checker ≠ verifier; human for irreversible | "chat done" node |
| Disk | three labels: install-state / overlay / artifacts | single `.boss` mush folder |
| Host | ≥2 hosts + gap column | Fake feature parity |
| DAG | artifact ids on edges | Stages without artifacts |

## Caption template

`Surfaces per cn-sw-runtime-surface; gates per determinism+authority; disk per config-overlay+artifact-truth; hosts per host-adapter. agents/ omitted (not default).`
