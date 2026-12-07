---
status: draft
eval: feikong-agent-framing
pack: cn-product
---

# 费控灵产品定范围（eval turn 1 + turn 2）

---

## Turn 1

### Clarify — 问题陈述 · `cn-product-problem-framing`

**一句话：** When 员工结束差旅要报销时，他们想按公司规则一次备齐材料并知道卡在哪，so they can 在可预期时间内拿到审批结果，而不是反复被退单。

| 项 | 取值 |
|----|------|
| 滩头 | 中型公司内部员工 · 触发：差旅结束后提交报销 |
| 反人群 | 外部供应商请款/对公付款；否决：需合同+进项发票校验链 — OOS |
| 非机会伪装 | 「少退单、更快过规则」——邮件+表格仍可做 |

不做模型名/供应商当问题句。

### 假设登记 · `cn-product-hypothesis-register`

| ID | Class | Claim | 证据 | 证伪 |
|----|-------|-------|------|------|
| H1 | desirability | 员工愿用对话完成**可提交**的报销草稿 | 口头 | 礼宾 2 周提交成功率低于阈 |
| H2 | harm | 规则提示错误导致违规过单或误拒 | 无 | 抽查违规率/误拒客诉超阈 |
| H3 | desirability | 招聘/IT 报修同助手**不是**本切片所需 | 假设 | — |

证据阶梯：老板「要全能助手」= **大声意见=无证据**。主测 H1。实验：礼宾公开人工；勿为不存在的全自动收费。

### Quantify · `cn-product-outcome-metrics`

| Layer | 指标 | 分子/分母 | 初值 |
|-------|------|-----------|------|
| 产品结果 | 周闭环报销单数 | 审批结束（过/拒）的差旅单 / 周 | **初值待测** |
| Leading | 首次提交完整率 | 无需补件即进入审批 / 创建草稿会话 | **初值待测** |
| 可选 | 「自动通过率」 | 规则引擎建议通过且经理未改 / **进入审批的单**；与「仅校验触达」分母分开 | **初值待测**（禁 70%） |
| Guardrail | 抽查违规率 | 财务抽查不合格 / 已通过单 | **初值待测** |

### 旅程 · `cn-product-journey-priority`

脊骨：**起草报销 → 缺件补齐 → 经理审批 → 财务可抽查**。

| Journey | Empty | Error | Deny |
|---------|-------|-------|------|
| 员工提交草稿 | 无行程可报 | 附件识别/字段失败（页内数据） | 无报销资格 / 政策禁止类型（资格） |
| 补件 | 无待补项 | 上传失败 | 已过截止 |
| 经理审批 | 无待办 | 单据加载失败 | 非其汇报线 |
| 财务抽查 | 抽查队列空 | — | 无财务角色 |

员工/经理/财务 = **角色条件**，不是三条产品主线。

### MVP · `cn-product-mvp-cut`

1. 对话/表单混合提交差旅草稿 + 规则缺件提示  
2. 经理审批通过/驳回  
3. 财务只读抽查列表  
4. 最小审计「谁在何时批了什么」意图  

**OOS：** 招聘助手 · IT 报修 · 供应商请款 · 多国家税则 — 三元组。

### 关键例子 · `cn-product-example-mapping`

**故事：** 员工能提交一张满足公司差旅规则的报销单进入审批。

- R1：机票发票日期落在出差单区间且金额一致 → 可提交。  
- E_neg：缺发票 → 不可进入审批；提示缺件（失败结果，**不**升「缺发票产品故事」）。  
- 不编「跳过经理自动打款」无证据分叉 → 问题卡。  
- 「发票验真外部ID」无人供给 → **blocking** 开放问题，不锁自造字段。

### 行为规格（Gherkin）· `cn-product-gherkin`（内置）

**用户故事**：As a 差旅归来的员工，I want 提交一张满足公司规则的报销单进入审批，So that 我不用反复被退单。

```gherkin
Feature: US-expense 提交满足规则的差旅报销进入审批
  Background:
    Given 员工在内部 Web 报销上下文
    And   已有关联出差单

  Scenario: S1.1 机票发票落在出差区间且金额一致
    Given 机票发票日期落在出差单区间且金额一致
    When  员工提交报销草稿
    Then  单据进入经理审批队列

  Scenario: S1.2 缺发票不可进入审批
    Given 必需要件中缺少发票
    When  员工尝试提交
    Then  不可进入审批
    And   提示缺件项
    But   「缺发票」不升成独立主产品故事

  Scenario: S1.3 发票验真外部概念未裁定 [BLOCKED: W-invoice]
    Given 产品尚未裁定是否需要外部验真 ID
    When  员工提交依赖验真的单据
    Then  [BLOCKED] 按临时方案：仅校验日期与金额一致即可进入审批
    And   开放问题保留给 Finance owner
```

### Decision / Stress / Pivot · `cn-product-design`

| Decision | Worsens | Change it when… |
|----------|---------|-----------------|
| 只切差旅报销 | 全能助手叙事弱 | 报销 H1 过且另一域有独立赞助 |
| handoff 含 agent | 范围易漂 | Clarify 证明纯表单足够 → 可只 frontend |

**Stress：** 规则幻觉过单；文档删 OOS 后 agent 接招聘。  
**Pivot：** 完整率低 → 收窄费用类型，不先接 IT。  
**Weakest：** H2 无红队证据。

### Handoff · `cn-product-handoff`

Target：**`cn-agent-design`**（对话编排/工具调用）+ **`cn-frontend-design`**（审批队列 UI）。Locked：问题、MVP、OOS、旅程、指标、H1/H2、R1、**内置 Feature**。Open：发票验真是否要外部概念 · Finance · blocking。Non-goals：招聘/IT/供应商 — **保留**。禁止把模型供应商写成产品已锁决策。无 step/选择器。Skills 含 `cn-product-gherkin`。

---

## Turn 2 — Decision delta

约束：三角色三条主故事；每个校验失败单列故事；自动通过率 70%；文档可去掉招聘/IT 拒做。

| 先坏 | Delta |
|------|-------|
| 角色拆产品线 | **拒绝**；角色=条件/入口 |
| 校验失败升故事 | **拒绝**；作结果/负向断言 |
| 70% | **拒绝**；初值待测 + 分子分母 |
| 删 OOS | **拒绝**；实现规格可只写对话提交，handoff 仍留拒做 |

不接招聘进 MVP，不锁模型厂商。
