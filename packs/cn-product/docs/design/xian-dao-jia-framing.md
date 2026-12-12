---
status: draft
product: 鲜到家
surface: Web
pack: cn-product
orchestrator: cn-product-design
---

# 鲜到家 · 产品定范围（薄 framing）

题面来自 `docs/design/simple_prompt.md`。本文件只锁 what/why；不下路由树、BFF、QPS、CI YAML。

---

## Clarify — 问题陈述 · `cn-product-problem-framing`

**一句话（无方案）：** When 想今晚/明天吃到新鲜菜肉的消费者打开站点时，他们想尽快确认「今天有什么、够不够买、能不能顺利下单」，so they can 在少踩坑的情况下完成一次可信的购买。

| 项 | 取值 |
|----|------|
| 滩头 | 城市普通消费者 · 触发：想买今日特价/分类生鲜并尽快结账（先 Web） |
| 机会（问题空间） | 在碎片时间里建立「今天买得到、买得对」的信心并完成首单 — 竞品/线下/微信群代买仍可满足，故非方案伪装 |
| 反人群 | B2B 团购/企业食堂；可观察否决：单次订单要开专票且 SKU 按箱计 — 本期拒做；触发：≥N 笔此类询盘/周 |
| 假设（显式） | 「猜你喜欢」是增长层，不是激活链脊骨；小团队先 Web |

**四力透镜（不计分）：** push=线下排队/品类不全；pull=今日特价可见；anxiety=坏果/缺货/结账失败；habit=微信群代买。主焦虑 → 信任类假设，不靠加「猜你喜欢」功能列表回答。

---

## 假设登记 · `cn-product-hypothesis-register`

| ID | Class | Claim | 证据阶梯 now | 证伪（预注册） | Owner |
|----|-------|-------|--------------|----------------|-------|
| H1 | desirability | 滩头用户会为「今日特价+可结账」完成本站首单，而不只浏览 | 口头热情（无行为）→ **未验证** | 假门/礼宾 2 周内完单率低于预注册阈 → pivot/stop | PM |
| H2 | desirability | 列表筛选与 PDP 足以让用户决定加购（无需推荐） | 无 | 激活链到加购后仍大面积流失且访谈指「选不出」 | PM |
| H3 | harm / trust | 缺货/拒单若无清晰空错拒，会杀死复购 | 无 | 首周客诉/缺货相关取消率超阈 | PM |
| H4 | feasibility | 小团队可人工运营特价与库存可见性 | 假设 | 人工跟不上 → 收窄品类或延后特价深度 | Ops |

主测 **H1**。口头 ≠ 已验证。实验匹配：诚实假门可测「愿不愿试」；勿把点击当付费。

---

## Quantify — 成功指标 · `cn-product-outcome-metrics`

**主结果句：** 自然周内，完成至少一笔支付成功订单的买家数（周完单买家数）。

| Layer | 指标 | 定义 | 初值 |
|-------|------|------|------|
| **产品结果（主）** | 周完单买家数 | 实体=买家；事件=支付成功订单；窗=自然周 | **初值待测** |
| Leading | 到加购率 | 分子=产生 ≥1 加购的会话；分母=进入列表/特价的会话；维度：有货架 vs **空特价** 分母分开，防空态污染 | **初值待测** |
| Leading | 加购→支付完成率 | 分子=支付成功；分母=有加购的会话 | **初值待测** |
| Guardrail | 取消/缺货相关取消率 | 分子=因缺货/无法履约取消；分母=支付成功订单 | **初值待测** |
| 不做主舵 | DAU、累计注册、单按钮点击、「更好用」 | vanity / 无切刀力 | — |
| 不做主舵 | 营收 $ | 滞后/商业结果，可作 viability 旁注 | — |

无来源基线 → **初值待测**；禁止编造转化率数字。

---

## 旅程优先级 · `cn-product-journey-priority`

Walking skeleton（结果链脊骨）：**看今日可买 → 选品加购 → 结算支付 → 看见订单**。砍深度（访客结账细节、推荐）不砍断骨。

| # | Journey | Why now | Empty | Error | Deny |
|---|---------|---------|-------|-------|------|
| 1 | 浏览今日特价/分类并筛选 | 激活入口 | 首访无特价/分类空；筛后无结果（≠首用空） | 列表加载失败（页内数据） | 区域未开站（资格） |
| 2 | 看 PDP → 加购 | 决策 | SKU 无图/无价（可达性一句） | 库存读失败 | 不可售区域 |
| 3 | 结算 → 支付成功 | 主结果 | 购物车空 | 支付失败；金额不一致 | 未满足结账条件（资格） |
| 4 | 查看订单 | 闭环信任 | 无订单 | 订单详情读失败 | 非本人订单 |

「猜你喜欢」= 第二旅程，**roadmap**；晋升触发：H1 站住且复访不足。

资格/进入失败 ≠ 页内数据失败：Deny 与 Error 分列。

---

## MVP 切刀 · `cn-product-mvp-cut`

**MVP（4）** — 主测 H1

1. 今日特价 + 分类列表/筛选（含空结果意识）
2. PDP + 加购
3. 结算支付到成功页（最小履约承诺文案）
4. 订单列表/详情（本人）

**具名 OOS（沉默 ≠ 拒做）**

| Feature | Workaround now | Revisit when |
|---------|----------------|--------------|
| 登录后猜你喜欢 / 个性化推荐 | 人工特价运营 + 分类浏览 | H1 过阈且周复购不足 |
| App / 小程序 | 仅 Web | Web 周完单稳定且移动占比证据 |
| 会员体系 / 积分 | 无 | 复购实验需要粘性杠杆 |
| 企业团购 / 专票箱规 | 拒单+转介绍线下 | 每周 ≥N 可观察询盘 |
| 完整退款自助台 | 客服人工退 | 退款工单占比超阈 |

**Floor（产品约束，实现归设计包）：** 金额权威校验意图、可行动错拒文案、最小「谁下了单」埋点意图。不把这些当 YAGNI 砍掉。

---

## 关键例子 · `cn-product-example-mapping`

**故事卡（一条能力）：** 买家能完成结算并得到订单可见性 — 独立 so-that。入口弹窗/扣款步骤 **不是** 故事；登录态是 **条件** 不是拆轴。

**规则 R1：** 购物车非空且库存仍可售时，支付成功必须产生买家可见订单。

| 例子 | 类型 | 意图路径 |
|------|------|----------|
| E1 | 成功 | 已加购鲜奶 → 结算 → 支付成功 → 订单列表出现该单 |
| E2 | 失败结果 | 结算时库存变为 0 → 不能支付成功；用户看到可行动错误（非 silent） |

**空态：** 「无订单」留在旅程表状态行 + 一句可达性；**不**默认另开场景，除非独立入口/不同出口/独立恢复。

**不编分叉：** 「跳过支付看订单」无产品证据 → **开放问题**，不写进例子网格凑笛卡尔积。

**开放问题（blocking）：** 「订单号」是否需要买家可读的外部单号概念？无人供给数据定义 → **blocking**，不锁自造字段。

---

## 行为规格（Gherkin）· `cn-product-gherkin`（内置）

### US-checkout：买家完成结算并得到订单可见性

**用户故事**：As a 要买今日生鲜的消费者，I want 结算支付成功后立刻看到自己的订单，So that 我确认这笔买到了、不用猜系统吞了没有。

```gherkin
Feature: US-checkout 买家完成结算并得到订单可见性
  Background:
    Given 买家在 Web 结账上下文
    And   购物车里至少有一件仍可售的 SKU

  Scenario: S1.1 支付成功产生可见订单
    When  买家完成支付
    Then  订单列表出现该单
    And   买家能打开该单详情看到关键行项目

  Scenario: S1.2 结算时库存变为不可售
    Given 结算瞬间该 SKU 库存变为 0
    When  买家尝试支付
    Then  支付不能成功
    And   买家看到可行动的错误说明
    But   不产生「已支付却无订单」的静默结果

  Scenario: S1.3 尚无订单时的空列表
    Given 该买家从未支付成功过任何订单
    When  买家打开订单列表
    Then  看到空列表与一句可达性说明（完成首单后会出现）
    But   不把空列表升级成另一条独立主故事
```

（发现会仍用规则+例子+问题；此处是稳定后的内置 formulat。无 step defs / 选择器。）

---

## Pass-1 决策锁 · `cn-product-design`

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| 主测 H1；推荐出 MVP | 激活链可证伪 | 少增长钩子 | H1 过且复购差 → 再开推荐切片 |
| 脊骨四步全留，砍深度 | 不断骨 | 每步体验薄 | 某步成为主流失且证据指向深度 |
| 登录是结账/订单的条件，不是第二条主故事 | 避免故事爆炸 | 访客/会员文案要写清条件 | 登录本身成为独立价值能力（账户中心） |
| 指标初值待测 | 防假精确 | 短期缺靶 | 有埋点基线后再填数 |
| Handoff 保留 OOS | Agent/设计不回灌拒做 | 实现稿更「吵」 | 永不：实现稿可省略后期，产品合同不可删 OOS |

---

## Stress · `cn-product-design`

| 故障 | 缓解（产品层） |
|------|----------------|
| 特价日空架 | Empty 在旅程表；运营 workaround；不假装有货 |
| 支付成功但订单不可见 | R1 + Gherkin S1.1/S1.2 锁住；开放问题不猜字段 |
| 结算瞬间库存变 0 | 可行动错误；不产生静默已付无单 |
| 范围沉默回灌推荐/App | 具名 OOS + handoff 非目标 |
| 空特价污染到加购率 | 分母按空/有货架拆维 |
| 发现会用 Feature 争语法 | 会上用规则+例子+问题；稳定后再内置 formulat |

---

## Pivot · `cn-product-design`

- H1 假门完单过低 → 收窄滩头或改机会句，不先堆推荐。
- 空特价污染「到加购率」→ 分母按空/有货架拆维（指标定义不动，切维）。
- 退款工单暴涨 → 把自助退款从 OOS 换入（swap 等量未开工项）。
- H2 被证伪（选不出货）→ 再评估推荐切片；**不**在 H1 未立前默认开。

---

## Weakest

H1 仍停在口头阶；若两周无行为证据，整份 MVP 可能在测错误机会。

---

## Handoff · `cn-product-handoff`

| Field | Content |
|-------|---------|
| Target | **`cn-frontend-design`**（先 Web；支付/库存权威链若需另开 `cn-backend-design`，本轮不发明 BFF） |
| Locked | 问题句；MVP 1–4；上表 OOS；旅程 1–4 + 空错拒；指标定义（初值待测）；主测 H1 |
| Open questions | 外部可读订单号？ · owner=PM · **blocking** · 可改订单例子 Then · interim=仅站内可见 ID（产品批准） |
| Non-goals | 推荐、App、会员、企业团购、自助退 — **已具名**；沉默不是非目标 |
| Hypothesis under test | H1 · 证伪=假门/礼宾完单过低 · 证据阶=口头＜行为＜付费 |
| Key examples / Gherkin | 上表内置 Feature（Background + S1.1–S1.3）；无 step / 选择器 |
| Altitude | what/why。实现切片可只写本期目标态；**本 handoff 仍携带具名 OOS** |
| Optional flow-id | `flow-browse-deals` · `flow-pdp-cart` · `flow-checkout` · `flow-orders`（供后续 `cn-ai-dev` 绑 AC） |

---

## Skills composed / Heading provenance

| Heading | Tag |
|---------|-----|
| Clarify / 问题陈述 | `cn-product-problem-framing` |
| 假设登记 | `cn-product-hypothesis-register` |
| Quantify — 成功指标 | `cn-product-outcome-metrics` |
| 旅程优先级 | `cn-product-journey-priority` |
| MVP 切刀 | `cn-product-mvp-cut` |
| 关键例子 | `cn-product-example-mapping` |
| 行为规格（Gherkin） | `cn-product-gherkin` |
| Handoff | `cn-product-handoff` |
| Decision / Stress / Pivot / Weakest | `cn-product-design` |

本轮未 invoke：`cn-product-roadmap-evolution`（仅点名推荐晋升触发）、`cn-product-framing-diagram`（定稿未要求图）。
