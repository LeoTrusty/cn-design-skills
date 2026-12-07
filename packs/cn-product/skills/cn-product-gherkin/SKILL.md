---
name: cn-product-gherkin
description: >
  This skill should be used when in-scope product stories need a built-in
  declarative Gherkin Feature block before handoff — not As-a alone, and not
  Cucumber automation. Formulate stable rules and key examples from
  cn-product-example-mapping into Feature / Background / Scenario. Do not use
  it to write step definitions, selectors, routes, or to debate syntax during
  discovery workshops.
---

# Gherkin formulat（内置行为规格）

把已稳定的故事卡 + 规则 + 关键例子 **内置** 成声明式 Gherkin Feature 块。  
用户故事一行（As a / I want / So that）不够；handoff 前范围内故事默认带完整 Feature。  
本技能写 **what 可观测行为**，不写 how（点击、选择器、路由、step defs）。

## When to / When NOT

**Use** after `cn-product-example-mapping`（或规则已明显、无需再开会）且故事已在 MVP；  
before / inside `cn-product-handoff`。**Don't** 在发现会上用 Feature 文件当白板（那会争语法）。  
**Don't** 写 Cucumber step definitions、`data-testid`、CI jobs（→ `cn-delivery-ci-gates`）。  
**Don't** 写 Figma 元素表、路由树、BFF（→ 设计 pack）。  
**Don't** 把问题卡或未批准猜测写进 Then。

## Clarify first

- 哪几条故事已过 so-that / 再入 / 条件轴三测？哪些仍是问题？
- 每条规则是否已有可证伪的关键例子（或已声明「规则已明显」）？
- Then 是否可用领域词观察？若会随 UI 文案/布局改写 → 重写，别 formulat。

## 内置产出形状

每条范围内故事输出：

```markdown
### US-n：<能力一句话>

**用户故事**：As a <角色>，I want <能力>，So that <价值>。

#### 行为规格（Gherkin）

​```gherkin
Feature: US-n <能力一句话>
  Background:
    Given <公共前置：角色/资格态 + 所在表面>
  Scenario: Sn.1 <主意图路径名>
    Given <仅写与 Background 的差异>
    When <用户动作（领域意图，非控件脚本）>
    And  <同一路径继续>
    Then <可观察结果，或 交给 US-x>
    But  <负向断言：不展示 / 不发生 X>（需要时）
  Scenario Outline: Sn.2 <同行为多变体>
    Given <… <占位> …>
    When  <…>
    Then  <…>
    Examples:
      | 占位 | …
      | …    | …
​```
```

关键字用英文；描述用语域语言。UI 原字可内嵌引号，但整句仍须是行为而非操作手册。

## Method

1. **只 formulat 已稳内容。** 故事卡、规则、关键例子来自 example-mapping；红问题留下 handoff。
2. **一 Feature = 一能力。** 账号态 / GTM 人群是 Given 或 Outline 行，不是拆 Feature 的轴。
3. **Background** 收该 Feature 公共 Given；各 Scenario 只写差异。
4. **Scenario 粒度 = 意图路径。** 同路径多步用 `When … And …`；另起仅因：分叉、成功 vs 失败/拒绝、中断恢复。
5. **同行为多变体** → `Scenario Outline` + `Examples`，禁止复制粘贴多条几乎相同的 Scenario。
6. **`And` = 同向追加；`But` = 排除/负向。** 空态呈现用 Then；互斥「不应出现 X」用 But。
7. **交棒。** 可独立再入的下游能力：`Then 交给 US-x`，下游另写 Feature 一次；调用方不复刻其内部路径。
8. **空态。** 纯空态默认并入可达性说明 + 必要时 But；仅独立入口/不同出口/独立恢复才单列 Scenario。
9. **中断恢复。** 恢复点 = 最后**已落定**状态；未落定半成品默认丢失，除非规则写明续作。
10. **Blocking。** 缺数据概念或未裁定规则：Scenario 标 `[BLOCKED: …]` + 产品批准的临时 Then，并在 handoff 留 owner；禁止把猜测写成锁定规格。
11. **自检：** 实现换皮后措辞是否仍成立？成立才过关。

## Options

| Shape | Use when |
|-------|----------|
| 完整 Feature（默认，内置） | 范围内且规则已稳 → handoff 必带 |
| Feature + `[BLOCKED]` 行 | 临时方案已批准，裁定前可开工 |
| 仅声明「规则已明显、无 Feature」 | 全体认为无分叉、无失败态、无恢复——须显式写出理由；默认不要用这条偷懒 |

## What fails

- 点击脚本：`visit /x`、`click`、`type into`、选择器、URL、SQL、`wait for`
- 一条 Scenario 同时证明两条规则
- 按未付费/已付费/persona 复制整份 Feature
- 问题卡伪装成带猜 Then 的 Scenario
- 为凑网格编造产品从未允许的跳过路径
- 把本技能当成 Cucumber 工程套件或 PRD 模板学

## Stress

- 发现会争论 Background 缩进，却不定规则
- Feature 文件被当成假设已验证的证据
- 内置变成「每条 toast 一条 Scenario」
- 下游把 product Feature 误读成必须可执行的 step 库

## Dos and don'ts

**Do:** 声明式；路径级；Background + Outline；负向用 But；交棒不复刻。  
**Don't:** step defs / 选择器 / 路由 / Figma 四列表；不要在 example-mapping 会上写 Feature。

## Related

- `cn-product-example-mapping` — *发现* 规则/例子/问题；本技能 *formulat*
- `cn-product-handoff` — *携带* 内置 Feature；问题仍走 Open questions
- `cn-product-journey-priority` / `cn-product-mvp-cut` — 哪些故事值得 formulat
- `cn-delivery-ci-gates` — 可执行自动化与 runners（本 pack 不指定）
