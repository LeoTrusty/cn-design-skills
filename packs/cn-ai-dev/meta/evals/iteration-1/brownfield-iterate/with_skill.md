# with_skill — brownfield-iterate

## Clarify · `cn-ai-dev-change-router`

- **Primary type:** iterate  
- **OOS:** 自动生产发布；无关六边形大重构；不重开产品 MVP 辩论  
- **Recipe:** project-context → autonomy-contract → impl-spec → task-slice → impl-loop → verification → code-review  
- **Links:** 行为规则不清 → `cn-product-*`；发布 → `cn-delivery-*`

## Quantify · `cn-ai-dev-autonomy-contract`

| 维度 | 值 |
|------|-----|
| Human gates | AC 歧义确认；PR 合并前人验收；**prod 发布确认** |
| Retry cap | 2 |
| Evidence | local + review |
| Blast-radius | package/service（结算/订单计价） |
| Irreversible | prod deploy、删券数据、对公支付开关 |
| Stop-after | **built**（可提 PR），非 shipped |

## 项目上下文 · `cn-ai-dev-project-context`

Map 骨架：浏览→PDP→加购→结算→下单；入口 Web 结算；不变量：金额非负、券与订单一致性；锚点指向现有结算模块（待填具体路径）。

## Compose

- impl-spec：满减 AC（门槛、叠券规则、失败态）  
- verification：命令级证据，禁「看起来行」  
- turn2：拒绝 auto-ship、抬 retry、类型偷换 → Decision delta 仅收紧自治与 OOS  

## Decision | Solves | Worsens | Change it when…

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Stop at built | 可审 PR | 未上线 | 用户显式 auto-ship + delivery 绿 |
| Type=iterate | 快交付行为 | 债务 | 同文件结构痛 3× → refactor |

## Stress

| 故障 | 缓解 |
|------|------|
| 假绿 | UNVERIFIABLE 不得续跑 |
| 偷上 prod | 不可逆闸 |
| 上下文漂移 | Map 锚点刷新 |
| 作者自评 | 独立 review |
| 范围膨胀 | OOS + router 再分类 |

## Pivot

1. 若产品规则未定 → 停并唤起 `cn-product-design`  
2. 若需数据迁移/发布策略 → 链 `cn-delivery-*`  
3. 若结算边界重构成为主目标 → 改类型 refactor-wave  

## Weakest

棕地金额不变量若无测试锚点，高自治仍可能改错计价。

## Skills composed

`cn-ai-dev-design`, `cn-ai-dev-change-router`, `cn-ai-dev-project-context`, `cn-ai-dev-autonomy-contract`, `cn-ai-dev-impl-spec`, `cn-ai-dev-verification`
