# Host adapter — deep dive

## Projection vs semantics

| Concern | Owner |
|---------|-------|
| Merge order, customize keys | config-overlay |
| Logical surfaces | runtime-surface |
| Path on disk / capability | **host-adapter** |

## Gap pattern

If Host B cannot hook Stop:

1. Matrix: hooks = N/A  
2. Degrade: checker exit must be respected by verifier gate + human if ignored  
3. Do not claim “mechanical deny” on Host B in marketing
