# Validate — 产品形态残壳重生（frontend / family）

> 协议：`meta/skill-distill/SKILL.md`。allow-new-block = **no**。  
> 原料：鲜到家定稿「故意只留 Clarify/产品形态」后按 `cn-frontend-design` 重生；对照审阅结论（**不以 git HEAD 项目正解为 ACCEPT 标准**）。  
> 实验测的是：残壳 + greenfield 方法纪律；不测「能否复原上一版 BFF catalog」。

## Validate

| Claim（决策句） | 裁决 | Strength | Route / Landing |
|-----------------|------|----------|-----------------|
| `status: settled` 但正文缺 Compose/Decision/Catalog 等 Required → 先 A 恢复先验或 B greenfield（改 draft/supersede）；禁止「补全 settled」+ 假 delta「先前无架构→add」 | ACCEPT | 默认 | `meta/REASONING-LOOP` 残壳闸 + `DESIGN-CONTRACT` + `cn-frontend-design` + `design-doc-review` |
| Quantify 可用域默认门；相对默认/先验的收紧或放宽须有据或标「初值待测」；禁止无来源假精确 | ACCEPT | 默认 | `REASONING-LOOP` Quantify 行 + `cn-fe-ux-budget` + review `fake-precision` |
| Weakest 优先点名 Clarify/Quantify 已写张力；新热点可并列不可顶替 | ACCEPT | 默认 | `REASONING-LOOP` Weakest 行 + `cn-frontend-design` + review 失智启发式 |
| 开放式设计 Pass-1 显式决策锁；Stress 与 Pivot 分节 | ACCEPT | 默认 | `REASONING-LOOP` 两遍 Compose / 强制块 + `cn-frontend-design` Answer |
| 旅程空/错/拒优先分表（空\|错\|拒），弱形态=快乐路径+文末括号 | ACCEPT | 默认 | `REASONING-LOOP` 注 + `cn-fe-requirements-scoping` + overlay 闸 |
| 多步支付：interaction FSM（含 reconciling）≠ domain status（强化编排合同） | ACCEPT | 默认 | `cn-frontend-design`（积木已有；编排强制露出） |
| 可收录首屏多资源：须闭合 RTT（loader-join 和/或屏形聚合）；BFF=skip 仅当 join 已过预算，禁止客户端瀑布却宣称过门 | ACCEPT | 默认 | `cn-fe-data-fetching` + overlay「首屏 RTT 故事」 |
| 结算热点轴：成交意图校验（quote 等）或显式 N/A；不规定 op 名/必须 BFF | ACCEPT | 默认（审轴） | overlay Hot axes / Compose gate |
| 默认必须 per-family BFF / 恢复旧 `/web/bff/*` path | REJECT | — | 项目正解；非技能默认 |
| 关键 JS 必须 250–300 或 180–220 KB | REJECT | — | 假精确；仅 starter / 初值待测 |
| 相对 HEAD 的 REGRESS 条写进 skill 正文当配方 | REJECT | — | 属 design-doc-review / eval fixture |
| 布局必须 `(commerce)` 分组 | REJECT | — | 组织偏好 |

## Landed

**Family**

- `meta/REASONING-LOOP.md` — Quantify/Weakest/Stress·Pivot；残壳 settled；Pass-1 决策锁注
- `meta/DESIGN-CONTRACT.md` — 对齐残壳 / 假精确 / Weakest / 分节
- `meta/design-doc-review/SKILL.md` — core 闸 + 失智启发式 + `fake-precision` 根因标签

**Frontend pack**

- `packs/cn-frontend/skills/cn-frontend-design/SKILL.md` — guardrails + Answer contract
- `packs/cn-frontend/meta/design-doc-review.overlay.md` — RTT / 成交校验 / 空错拒表 / Pass-1 / 残壳轴
- `packs/cn-frontend/skills/cn-fe-ux-budget/SKILL.md` — provenance / 初值待测
- `packs/cn-frontend/skills/cn-fe-data-fetching/SKILL.md` — RTT 闭合；budget theater stress
- `packs/cn-frontend/skills/cn-fe-requirements-scoping/SKILL.md` — 分旅程空错拒表

## 邻域不回归（本轮自检）

- Stress / Pivot / Catalog+map / out-of-scope / Settled 守恒：**保留并加严**，未删减 Required。  
- 未把「必须 BFF」写进 family 或 data-fetching 默认配方（Fork 通过）。  
- 未改 mobile/agent/backend 正文（无跨包复制）。

## 未落地（有意）

- 不自动改 `docs/design/xiandaojia-consumer-shop.md` 回 HEAD（项目稿 ≠ 技能）。残壳重生应用路径 B 时，产品稿应改 status 为 draft/supersede——留给设计会话。
