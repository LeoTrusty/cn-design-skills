# Validate — 交互/业务呈现状态机（frontend）

> 协议：`meta/skill-distill/SKILL.md`。allow-new-block = **no**。  
> 原料：Stately XState modeling；阿里云「订单页可验证状态机」；FE system-design wizard/checkout。  
> 注：本轮 shell 一度极慢（~60s），误判 daemon 挂起；事后确认 webbridge 正常
> （extension 已连，`navigate` 打开阿里云订单状态机文成功）。落地材料含该文 + Stately/FE 造题交叉验证。

## 前后端差异（定调）

| | Backend 域状态机 | Frontend / App 交互状态机 |
|--|------------------|---------------------------|
| 权威 | DB/服务拒绝非法迁移 | UX 一致性；**不能**替代域校验 |
| 典型态 | `pending_payment → paid` | `editing → submitting → reconciling` |
| 失败 | 事务/幂等拒绝 | 禁二次支付 CTA；poll 结果 |

## Validate

| Claim（决策句） | 裁决 | Strength | Route / Landing |
|-----------------|------|----------|-----------------|
| domainStatus ≠ interactionPhase ≠ derivedActions — 禁止压成一个字段 | ACCEPT | 默认 | `client-state` + `server-state` |
| 域生命周期字段是 remote snapshot；客户端 transition table 只闸 UX | ACCEPT | 默认 | `server-state` stress/don't + `client-state` |
| 合法 `(state,event)→next` 重要时用 transition table；开/关开关用 enum/普通值 | ACCEPT | 默认 | `client-state` options/trade-offs |
| 并行 boolean 表达互斥阶段 → 禁止 | ACCEPT（已有强化） | 默认 | `client-state` |
| place-order 超时 → reconciling，不回到可点 Pay | ACCEPT | 默认 | `client-state` + `error-ux` |
| 隐藏按钮 ≠ 授权；服务端仍拒非法迁移 | ACCEPT | 默认 | `server-state` don't + client derivedActions |
| Wizard：phase=态，字段值=context；URL 意图须被 machine gate | ACCEPT | 可选 | `client-state` deep-dive |
| 默认引入 XState 库 | REJECT | — | 模型优先；库是 provider/实现细节 |
| 背诵状态机学术定义 / Redux 中间件顺序 | EVAL-ONLY | — | 不进正文 |
| 后端订单状态机细节复制进 FE | REJECT | — | 归属 `cn-backend-*`；FE 只链接契约 |

## Landed

- `cn-fe-client-state` SKILL + deep-dive
- `cn-fe-server-state` clarify/stress/don't
- `cn-fe-error-ux` stress
- `cn-frontend-design` guardrail + heading

## Mobile

同构 claim 落独立份：`packs/cn-mobile/docs/distill/validate-interaction-fsm.md`（补 kill/deep-link）。
