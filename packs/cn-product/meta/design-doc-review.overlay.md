# design-doc-review overlay — cn-product

评分由 `meta/design-doc-review/SKILL.md` 加载。此处只放 **产品定范围** 特化闸；家族 Clarify/Stress/Pivot 等见 core。

## Quantify dimensions

对齐 `REASONING-LOOP` product 行 + `cn-product-outcome-metrics`：成功指标（含单位/时间窗）、假设置信度或风险等级、MVP 旅程数（2–4）、明确拒做项数。

## Compose gates

| 检查项 | Pass 标准 | 典型失败 | When required |
|--------|-----------|----------|---------------|
| Heading provenance | 标题含 owning `cn-product-*` | 无 skill 标签 | 该 pack 定稿/回复 |
| 一句话问题 | 主体 + 情境 + 痛点/进展 + 期望结果；机会不是方案 | 只写产品名/愿景；句中已是唯一功能 | 始终 |
| 假设登记 | ≥1 关键假设 + 如何证伪 | 假设与功能清单混为一谈 | 始终 |
| 成功指标 | 可观测 outcome（非只 vanity） | 「更好用」「提升体验」无单位 | 始终 |
| MVP 切刀 | 2–4 能力 + **具名** OOS（含谁不服务）；沉默不算拒做 | 范围无限、拒做口头禅、或靠省略 | 始终 |
| 旅程优先级 | 有序；含失败/拒绝路径意识；结果所需链路不断骨 | 只快乐路径；或砍掉完成结果的那一步 | 始终 |
| 关键例子 | 有争议的规则有关键例子或写明「规则已明显」；一条故事=一个能力；未决是问题不是场景；不编造分叉 | 按账号态拆故事；点击脚本当例子；为穷尽编出跳过路径 | 规则有争议时 |
| 行为规格 Gherkin* | 范围内已稳故事带完整 Feature（Background + 路径级 Scenario）；声明式；无 step/选择器 | 只有 As-a 一行；点击脚本 Feature；按账号态复制整份 Feature | 准备 handoff 时 |
| Handoff* | 下游 pack + 锁定的 what/why；开放问题有 owner 且标明 blocking；内置 Feature 随合同走 | 假装架构已定；未决边界被写成 locked；沉默当 non-goal；跳过 Feature | 准备进设计时 |
| 不越界 | 无路由树/BFF catalog/QPS 深写冒充产品 | 用技术选型当需求 | 始终 |

\* 范围内强制。

## Hot decision axes（delta 优先扫）

1. 问题陈述（谁的什么痛）  
2. 主旅程排序  
3. MVP 切刀 / 拒做清单  
4. 成功指标与时间窗  
5. 关键假设与证伪方式  
6. 目标客户端（Web/App/Agent…）→ handoff 目标 pack  
7. 商业/合规硬约束是否进 MVP  
8. 残壳 settled：A 恢复 / B greenfield  

## Inconsistency heuristics

- 成功指标与主旅程对不上  
- out-of-scope 里的能力又出现在 MVP  
- handoff 声称「架构已定」却无 Change-it  
- Weakest 只谈技术栈，不谈假设/切刀风险  
- 把 BFF/SSR/微服务写进产品定稿当需求  
- 用「用户说会用」把假设标成已验证  
- 未具名的相邻人群/功能被 handoff 当成范围内  
- 用可执行 Cucumber/step/选择器套件或 UI 步骤冒充产品定稿（缺声明式 Feature 同样失败）  

- 把 backbone 上完成结果的步骤排到 MVP 之外  

## Skills composed prefix

`cn-product-*`（编排器记为 `cn-product-design`）
