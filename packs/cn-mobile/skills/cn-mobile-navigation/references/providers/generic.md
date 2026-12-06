# cn-mobile-navigation — provider: generic

| Knob | Starter | Notes |
|------|---------|-------|
| Default IA | Tabs + nested stacks | Parallel top-level tasks |
| Identity | Entity id in route args | Not full objects |
| Shareable UI | Params that survive recreate | High-churn → memory |
| Overlays | Destination if shareable/back-worthy | Else local overlay |
| Deep links | Explicit graph mapping + auth defer | No secrets in query |
