# Validate — Gherkin 内置（r5 / DISA-3）

> 原料：本地 `edgen-product-docs/.codex/skills/prd-writer`（Gherkin Feature 方法论，去业务化）+ `V3.0/V3.0.6/PRD/*.md` 的 **Gherkin 输出格式**（非业务内容）；外部：cucumber better-gherkin / gherkin-rules / example-mapping / Gojko GWT。  
> 博客与项目 PRD 是原料不是权威。  
> **覆盖协议默认：直接落地；允许新建积木。**  
> session：`distill-DISA-3`。  
> 状态：**已落地（2026-12-07）**；evals iteration-2 已 scored。

## 新建积木理由（必写）

| 旋钮 | 本轮 |
|------|------|
| 先前默认 | r3：Gherkin = example-mapping Options 里的**可选**表述；**禁止** `cn-product-gherkin` |
| 任务反馈 | 「用户故事不够好，将 Gherkin **作为内置**」 |
| options 集合变化 | 交付物从「As a / I want / So that ± 可选 GWT」→「**每条范围内故事必须附完整 Feature 块**」 |
| 现有积木装不下 | `example-mapping` 仍须在发现对话里用规则/例子/问题，**禁止**会上争语法；若把内置 Feature 硬塞进同一积木，Options/Stress 自相矛盾 |
| 裁决 | **新建** `cn-product-gherkin`：负责稳定故事的声明式 formulat；自动化/step/选择器仍归 delivery |

## Validate

| Claim | 裁决 | Strength | Landing |
|-------|------|----------|---------|
| Handoff / 定稿前，每条 **范围内、规则已稳** 的故事内置完整 `Feature` 块（Background + 路径级 Scenario）；仅 As-a 一行不够 | ACCEPT | **默认（内置）** | **新** `cn-product-gherkin` |
| 发现阶段仍先 example-mapping（规则+关键例子+问题）；问题卡与未稳规则 **不进** Feature；会上不靠 Feature 文件开会 | ACCEPT | 默认 | example-mapping 保持；gherkin **When NOT**=发现会 |
| 格式骨架（去 Edgen 业务）：`Feature` = 一条 so-that 能力；`Background` = 公共 Given；`Scenario`/`Scenario Outline`+`Examples`；`And` 同向、`But` 负向；关键字英文、描述用语域语言 | ACCEPT | 默认 | gherkin |
| 一条 Scenario = 一条意图路径（可 When…And… 串），只在分叉 / 不同结果 / 中断恢复另起；禁止点击脚本与随 UI 变的措辞 | ACCEPT | 默认 | gherkin（与 r4 故事边界一致） |
| 账号态/人群是 Given 条件或 Outline 行，不是拆 Feature/US 的轴；可再入能力用 `Then 交给 US-X` 交棒，能力只写一次 | ACCEPT | 默认 | gherkin |
| 纯空态默认并入状态/可达性 + 必要时 `But`；独立落点/出口/恢复才单列 Scenario | ACCEPT | 默认 | gherkin |
| 未决问题 → handoff 开放问题；若临时方案已产品批准，可在 Scenario 标 `[BLOCKED: …]` + 临时 Then，禁止猜 Then 当锁定 | ACCEPT | 默认 | gherkin → handoff |
| Cucumber step definitions、选择器、CI runners、路由树、Figma 元素四列表、整份工程 PRD 模板 | REJECT | — | delivery / frontend；不进 product |
| Edgen A/B/C cohort、NPS、凭证、模块路径、飞书流程 | REJECT | — | 项目绑定 |

## 落地清单

1. 新建 `skills/cn-product-gherkin/SKILL.md`
2. 改 `cn-product-example-mapping`：Formulation 从「可选更晚」→「稳定后 **必须** 交 `cn-product-gherkin`」
3. 改 `cn-product-handoff`：Key examples 字段改为内置 Feature 块（仍无 step/选择器）
4. 改 `cn-product-design` 路由 / Guardrails / Heading provenance / 积木表
5. `OWNERSHIP.pack.md` + 家族 `meta/OWNERSHIP.md` Product 行
6. README · design-doc-review overlay · distill README · visited-urls
7. evals 断言 / trigger 近失 → 续跑 skill-evals iteration-2
