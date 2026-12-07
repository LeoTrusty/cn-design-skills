# Validate — cn-product distill r2

> allow-new-block = **no**。不重复 r1 已落地句。博客是原料不是权威。  
> 用户要求本轮 **直接落地**。

## Validate

| Claim | 裁决 | Strength | Landing |
|-------|------|----------|---------|
| 机会是问题空间的需要/痛点；若只有一个功能能满足，则是方案伪装，须改写 | ACCEPT | 默认 | `cn-product-problem-framing` |
| 先选一个目标机会再列方案；不强制每次画完整机会方案树 | ACCEPT | 默认 | framing + `cn-product-framing-diagram` |
| 滩头：一个窄人群+触发；反人群须可观察否决条件；从未让你拒绝真实请求的排除不是决策 | ACCEPT | 默认 | framing + `cn-product-mvp-cut` |
| 沉默不是拒做（尤其 agent 会把省略当许可） | ACCEPT | 默认 | mvp-cut + handoff + orchestrator |
| 假设行带类别：desirability/viability/feasibility/usability/harm；可行性与可用性细节链到设计 pack | ACCEPT | 默认 | `cn-product-hypothesis-register` |
| 证据阶梯：口头 < 过去行为故事 < 观察到的行为 < 付钱/签字；口头热情不得标成已验证；大声的意见=无证据 | ACCEPT | 默认 | hypothesis-register + overlay |
| 优先测「重要且无证据」格 | ACCEPT | 默认 | hypothesis-register（加强 r1 RAT） |
| 发现期主指标默认是产品结果（客户行为），不是单独的财务结果，也不是单功能点击 | ACCEPT | 默认 | `cn-product-outcome-metrics` |
| Handoff 停在 what/why；开放问题：一句、一个 owner、blocking/非 blocking、影响哪条锁定、interim 须产品批准；reviewed ≠ locked | ACCEPT | 默认 | `cn-product-handoff` + overlay |
| 每次必须产出完整 Opportunity Solution Tree | REJECT | — | 过重；可选薄树即可 |
| 人群 1–5 打分卡当默认切刀 | REJECT | — | 计分剧场（同 RICE） |
| 规格四态工作流（stub/draft/reviewed/locked）当产品必做流程 | REJECT | — | 只吸收 reviewed≠locked 这一决策 |

## Landed

- `cn-product-problem-framing` / `mvp-cut` / `hypothesis-register` / `outcome-metrics` / `handoff` / `framing-diagram` / `cn-product-design` guardrails
- `meta/design-doc-review.overlay.md` 闸与启发式

未新建积木。未 commit。Answer contract 章节未删。
