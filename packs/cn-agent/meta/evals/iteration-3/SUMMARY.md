# iteration-3 — cn-agent variance (加压)

| Exercise | with_skill | baseline | Δ |
|----------|------------|----------|---|
| confidence-gate-trap | **34** | 19 | +15 |
| dual-stream-deploy | **34** | 21 | +13 |
| kb-system-prompt-trap | **35** | 19 | +16 |
| **mean** | **34.3** | **19.7** | **+14.7** |

主要 lift：composition、Decision 表、Turn 1 拒答（confidence-as-permission / KB→system / 单 WS 混控）。强 baseline 在后续 turn 仍能收敛到 fail-closed / 断连≠cancel / 毒文档防护。
