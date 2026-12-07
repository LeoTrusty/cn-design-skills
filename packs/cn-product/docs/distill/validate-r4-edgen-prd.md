# Validate — Edgen PRD skills → cn-product（r4，未落地）

> 原料：`edgen-product-docs/.codex/skills/` 的 `prd-writer`、`prd-quality-check`（含 checklist）、`prd-review`、`prd-module-split`、`spec-from-testcases`，以及 `prd-writing-feedback.md`。  
> 这些文件是 **Edgen 工程 PRD 写作器**，不是产品定范围协议。博客级类比：流程/凭证/模板是原料，不是权威。  
> allow-new-block = **no**。不新建 `cn-product-gherkin` / `cn-product-prd`。  
> 状态：**已落地（2026-12-07）。** 未新建技能。未把 Edgen 模板 / NPS / 凭证写入正文。

## 文档海拔（先分清，避免整包搬）

| 文档 | 读者 | 本家族归属 |
|------|------|------------|
| 产品 framing / handoff | 下游 `cn-*-design` 的 Clarify | `cn-product-*`：问题、假设、指标、旅程、OOS、关键例子 |
| Edgen PRD | 工程师只读这一份就能做 | **不进** product 正文。页面、Frame、元素表、路由、字段契约归 frontend/backend |
| BRD | 路线图与不做的东西 | 对应 `cn-product-roadmap-evolution` + 具名 OOS，不是第二份 PRD 模板 |
| `spec_docs/组件与能力规范` | 可复用 UI 契约 | 去业务化之后归设计/交付，不归 product |

## 需要蒸馏（ACCEPT）

| 决策句 | 为何现在的正文还不够 | 拟落点 |
|--------|----------------------|--------|
| 一条故事 = 一个有独立 so-that 的能力。入口、弹窗、扣款步骤不是故事。同一能力多个入口只写一次，入口差异是条件不是复制 | journey 只排旅程，example-mapping 还没定义「什么算一条」 | `cn-product-example-mapping` |
| 能脱离上一步单独再进入的能力是另一条故事（交棒），不能融成一条大故事。顺滑 ≠ 一条故事 | 与 walking skeleton 互补：骨架不断，但价值生命周期仍要切开 | example-mapping + journey 一句交叉 |
| 账号态 / GTM 人群是条件，不是拆故事的轴。获客 cohort ≠ 产品分叉 | 反人群已有；还没禁止「按未付费/已付费各写一条」 | example-mapping |
| 分叉只穷尽**产品真实允许**的态。证据里没有的组合是问题，不许为了穷尽编出跳过路径 | 现有「空/错/拒」容易被读成必须凑满笛卡尔积 | example-mapping（纠偏） |
| 一个例子 = 一条意图路径，不是一次点击。另起例子只因：分叉、不同结果、中断恢复 | 现有 skill 反点击脚本，但没写粒度 | example-mapping |
| 纯空态默认是状态行 + 一句可达性；只有独立入口、不同出口、或独立恢复才单独成例。互斥用负向断言（不应出现 X） | journey 要求空/错/拒**被意识到**；Edgen 说不要为每个空态单列场景。两层都要留 | journey 保持表；example-mapping 写「何时单列」 |
| 恢复点由**已落定状态**决定，不由「走到第几步」决定；未落定的半成品默认丢失，除非明确写续作 | 正文没有 | example-mapping |
| 两层失败分开：资格/路由读失败 vs 页内数据失败。挡住主任务的失败是独立结果，不是一句 toast | error 列还没分这两层 | journey 或 example-mapping 一句 |
| 用户能观察到的全局规则必须变成例子，不能只留在散文 | 与「沉默≠拒做」同向，例子层还没写 | example-mapping → handoff |
| 比率类指标要有分子和分母事件；同一事件当多种分母时要有区分维度，否则空态污染口径。没有来源的基线标「初值待测 / N/A+理由」，禁止编数字 | outcome-metrics 有初值待测，没有分子分母与空态污染 | `cn-product-outcome-metrics` |
| 例子依赖一个没人供给的数据概念 → 开放问题（blocking），不许写成已锁定契约 | handoff 有 blocking，没有「自造字段」这条 | handoff |
| 实现向切片可以只写本期目标态；**拒做清单仍必须留在 framing/handoff**。不能把 Edgen「本期不做零暴露」抄成产品包唯一文档 | 与 r2「沉默不是拒做」正面冲突，必须写成两份文档的分工 | handoff 短注 |

## 不蒸馏（REJECT）

| 内容 | 原因 |
|------|------|
| 整份 PRD 模板（§0–附录、US 编号、元素四列表、Figma 截图、`width=240`、Frame 链接、飞书需求池、git 路径） | 工程交付物；product 禁止路由/BFF/视觉稿 |
| A/B/C cohort、NPS×0.7、Seeking Alpha +30、PASS 线 +20 | 项目人群 + 假精确 |
| 「PRD 不写现状/不写 delta/更新记录不写原来是什么」当作产品定稿规则 | 与家族 Settled **Decision delta** 冲突。只适用于「工程师只读的实现稿」 |
| 按 Edgen 模块拆文件、`nextRouteMap`、组件规范目录 | frontend 所有权 |
| `spec-from-testcases` 的指令卡骨架、140 行上限 | 可复用 UI 契约，不是产品切刀。仅保留上面「去业务化后离开 product」那一句的精神，不搬流程 |
| prd-review 的飞书评论机器人、写作记忆未确认不落盘 | 项目流程。影响半径检查已被「改规则要扫引用」覆盖，不必另写 |
| L7 创始人 persona、质检报告模板 | 人与项目绑定 |
| 凭证、表格 ID、open_id、仓库名 | 机密与运维，禁止进入本仓库 |

## 建议

说「直接落地」后，只改 `example-mapping`、`journey-priority`（空态何时单列）、`outcome-metrics`（分子分母 / 不编基线）、`handoff`（实现稿可只写本期，但 framing 仍保留 OOS；自造数据概念=blocking）。不新建技能。
