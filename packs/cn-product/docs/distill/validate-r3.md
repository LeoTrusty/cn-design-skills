# Validate — cn-product distill r3

> allow-new-block：用户问 Gherkin 是否应单独成技能，并要求落盘。  
> 结论：**不建 `cn-product-gherkin`**。Gherkin 是可选表述；决策方法是 example mapping。自动化归 `cn-delivery-ci-gates`。  
> 新建 `cn-product-example-mapping`（options 集合与旅程/handoff 不同：规则 / 例子 / 问题 / 延后故事）。

## Validate

| Claim | 裁决 | Strength | Landing |
|-------|------|----------|---------|
| 发现对话默认用规则+关键例子+问题；会上写正式 Gherkin 通常干扰共识 | ACCEPT | 默认 | **新** `cn-product-example-mapping` |
| 结果未知 = 问题，不是例子；问题不进 feature 文件 | ACCEPT | 默认 | example-mapping → handoff |
| 蓝卡过多则切片；一规则例子过多则拆规则（常为校验 vs 使用） | ACCEPT | 默认 | example-mapping + mvp-cut |
| 规格是领域行为，不是点击脚本；措辞若随 UI 变就写错层 | ACCEPT | 默认 | example-mapping |
| 关键例子少量；穷举矩阵不是产品正文 | ACCEPT | 默认 | example-mapping |
| 稳定后可用声明式 Given/When/Then；故事卡与问题卡不进 feature | ACCEPT | 可选 | example-mapping Options |
| 单独的 Gherkin/Cucumber 产品技能、step 定义、选择器 | REJECT | — | 格式不是积木；执行归 delivery |
| 结果所需链路是 backbone：砍深度不砍断骨 | ACCEPT | 默认 | `cn-product-journey-priority` |
| 四力是透镜不是打分；焦虑/习惯常比加功能更该当主假设；一次访谈≠流行度 | ACCEPT | 默认 | `cn-product-problem-framing` |
| 无行为变化的交付物不是能力 | ACCEPT | 默认 | mvp-cut（impact） |
| Appetite = 自选时间预算约束范围，不是估算，也不是全家默认两周/六周 | ACCEPT | 可选 | `cn-product-mvp-cut` |
| 实验按未知选：假门（须诚实、点击≠付费）、礼宾（公开人工）、绿野仙踪（勿为不存在的自动化收费） | ACCEPT | 默认 | `cn-product-hypothesis-register` |
| 必须每次画完整 impact map / story map | REJECT | — | 只吸收决策句，不强制图 |

## Landed

- 新技能 `skills/cn-product-example-mapping/SKILL.md`
- ownership（pack + `meta/OWNERSHIP.md`）、orchestrator 路由、README 表、review overlay
- framing / journey / mvp / hypothesis / handoff 补丁

未 commit。未把 Cucumber 写进 delivery 正文（本轮无 delivery claim 需要改其配方）。
