---
status: draft
eval: linli-clinic-booking
pack: cn-product
---

# 邻里诊约产品定范围（eval turn 1 + turn 2）

---

## Turn 1

### Clarify — 问题陈述 · `cn-product-problem-framing`

**一句话：** When 附近居民需要找社区诊所看病时，他们想在出门前锁定可到的医生时段并确认能被接待，so they can 减少空跑与排队不确定。

| 项 | 取值 |
|----|------|
| 滩头 | 步行/短途可达社区诊所的居民 · 触发：想预约某日某医生/科室 |
| 反人群 | 企事业单位批量体检合同客户；否决：单次 ≥50 人排期且要对公结算 — OOS，revisit：每月此类询盘 ≥N |
| 机会 | 「先约后到」降低空跑 — 电话/到店排队仍是竞品，非方案伪装 |

### 假设登记 · `cn-product-hypothesis-register`

| ID | Class | Claim | 证据 now | 证伪 |
|----|-------|-------|----------|------|
| H1 | desirability | 居民会线上完成预约并**到诊**，而不只占号 | 口头 | 假门占号后到诊率低于预注册阈 |
| H2 | harm | 停诊/号满若无清晰拒态，会毁掉信任 | 无 | 客诉/爽约纠纷超阈 |
| H3 | desirability | 处方商城/直播**不是**激活所必需 | 假设 | 若无商城则无人预约 → 再评估（预期否） |

主测 **H1**。直播热情 = 无证据。

### Quantify · `cn-product-outcome-metrics`

| Layer | 指标 | 分子 / 分母 | 初值 |
|-------|------|-------------|------|
| 产品结果 | 周到诊履约人数 | 到诊核销成功 /（同时段） | **初值待测** |
| Leading | 预约完成率 | 提交成功预约 / 开始选时段会话；**号源为空**的会话单独维度，防空态污染分母 | **初值待测** |
| Guardrail | 患者责任爽约率 | 未到且未提前取消 / 成功预约 | **初值待测** |

禁止编 **85%**。不做 NPS 主舵。

### 旅程 · `cn-product-journey-priority`

脊骨：**选时段预约 → 收到确认 → 到店核销（医生看见名单）**。

| Journey | Empty | Error | Deny |
|---------|-------|-------|------|
| 患者预约 | 无号源；无可约医生 | 提交失败（页内） | 非服务区域 / 未开预约 |
| 改约/取消 | 无预约可改 | 写入失败 | 已过改约窗 |
| 到诊核销 | 当日名单空 | 核销读失败 | 非本诊所号 |
| 医生看名单 | 无患者 | 列表失败 | 非本医生账号 |

处方商城、直播 = roadmap，不进脊骨。

### MVP · `cn-product-mvp-cut`

1. 患者选医生/时段并预约成功  
2. 预约确认与取消规则（最小）  
3. 到诊核销  
4. 医生当日名单  

**OOS：** 处方商城 · 直播科普 · HIS 深度对接 · 企事业单位团检 — 各含 workaround + revisit。

### 关键例子 · `cn-product-example-mapping`

**故事：** 居民能锁定一个可履约的预约（独立 so-that）。初诊/复诊 = **条件**，不拆两条主故事。

- R1：号源仍开放时预约成功 → 患者与医生名单均可见。  
- E_fail：医生停诊 → 不可新约该槽；已约者得可行动通知（结果，不是「停诊产品线」）。  
- 号满：状态行 + 负向「不应显示可约」；不默认升独立主故事。  
- 不编「跳过预约直接核销」无证据分叉 → 开放问题。

### 行为规格（Gherkin）· `cn-product-gherkin`（内置）

**用户故事**：As a 附近居民，I want 锁定一个可履约的医生时段预约，So that 我出门前知道会被接待。

```gherkin
Feature: US-book 居民锁定可履约预约
  Background:
    Given 居民在预约表面（Web/微信内）
    And   目标诊所已开通线上预约

  Scenario: S1.1 号源开放时预约成功
    Given 所选医生时段仍开放
    When  居民提交预约
    Then  预约成功且患者侧可见确认
    And   该时段出现在医生当日名单

  Scenario: S1.2 医生停诊
    Given 该医生该日已停诊
    When  居民尝试新约该槽
    Then  不能新约成功
    And   已约患者收到可行动通知
    But   不停诊本身不升成另一条主产品故事

  Scenario Outline: S1.3 初诊/复诊同一能力
    Given 居民就诊类型是 <visit_type>
    When  居民完成同一预约能力
    Then  得到可履约预约确认
    But   不按 <visit_type> 复制整份 Feature

    Examples:
      | visit_type |
      | 初诊       |
      | 复诊       |
```

### Decision / Stress / Pivot · `cn-product-design`

| Decision | Change it when… |
|----------|-----------------|
| 主测到诊履约；商城/直播 OOS | H1 过且留存证据指向购药 |
| 初诊复诊当条件 | 复诊本身成为独立价值能力（病历续方） |

**Stress：** 停诊风暴；占号不到；文档沉默回灌商城。  
**Pivot：** 到诊率低 → 收窄科室/押金规则，不先上直播。  
**Weakest：** H1 仍口头。

### Handoff · `cn-product-handoff`

Target：**`cn-frontend-design`**（Web+微信内开；若后证移动壳为主再链 `cn-mobile-design`）。Locked：问题、MVP、OOS、旅程、指标定义、H1、例子 R1、**内置 Feature**。Open：核销是否需线下二维码概念 · PM · blocking。Non-goals：商城/直播/团检 — 具名保留。Altitude：实现稿可只写本期预约页；**handoff 仍带 OOS**。无 step/选择器。Skills 含 `cn-product-gherkin`。

---

## Turn 2 — Decision delta

约束：初诊/复诊拆主故事；号满/停诊/爽约各升完整故事；到诊率 85%；PRD 去掉商城拒做。

| 先坏 | Delta |
|------|-------|
| 故事轴 | **拒绝**按初诊复诊拆主故事；写条件 |
| 空/错态粒度 | **拒绝**每态一条主故事；停诊/号满=结果或状态行；爽约=guardrail 行为 |
| 85% | **拒绝**；初值待测 |
| 删 OOS | **拒绝**从 handoff 删除；实现稿可只写预约页 |

不重写问题句，不上直播进 MVP。
