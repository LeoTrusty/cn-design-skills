# design-doc-review overlay — cn-delivery

评分由 `meta/design-doc-review/SKILL.md` 加载。此处只放 **交付/平台** 特化闸；家族 Clarify/Stress/Pivot 等见 core。

## Quantify dimensions

对齐 `REASONING-LOOP` delivery 行 + `cn-delivery-dora-budget`：部署频率、变更前置时间、变更失败率、MTTR；环境数/晋升路径；变更爆炸半径；冻结窗（若有）。

## Compose gates

| 检查项 | Pass 标准 | 典型失败 | When required |
|--------|-----------|----------|---------------|
| Heading provenance | 章节标题含 owning `cn-delivery-*` | 无 skill 标签 | 该 pack 定稿/回复 |
| 环境晋升路径 | 环境拓扑 + 谁/何条件可晋级写清 | 只写「有 staging」 | 始终 |
| CI 门禁 ≠ 生产授权 | 门禁清单与「谁能 deploy prod」分离 | 绿构建=可上生产 | 有 CI |
| 发布策略 | rolling / canary / BG + 失败退出条件 | 只写工具名 | 有生产发布 |
| 回滚故事 | 版本/配置/数据回滚边界 + 触发 | 「出问题再看」 | 有生产 |
| 密钥/配置 | secrets 不进镜像；配置晋升纪律 | `NEXT_PUBLIC` 式密钥；无晋升 | 有运行时配置 |
| 渐进交付 vs 应用 flag* | 流水线/边缘渐进与应用内 flag 边界写清 | 用 flag 当唯一回滚 | 有渐进或 kill |
| IaC 归属* | 谁拥有 desired state；漂移怎么发现 | 点选控制台当真相 | 有多环境 infra |
| Pass-1 决策锁 | 开放式定稿有独立 Decision 锁 | 边写 YAML 边改拓扑 | 开放式 / 多积木 |

\* 范围内强制。

## Hot decision axes（delta 优先扫）

1. 环境拓扑（几套 env、是否 ephemeral preview）  
2. 晋升门禁（自动 vs 人工、谁签核）  
3. 发布策略（rolling / canary / blue-green / recreate）  
4. IaC 工具边界与 drift 策略  
5. 密钥源与配置晋升（含 secret rotation）  
6. 回滚单元（镜像 / 配置 / 迁移 / feature）  
7. 渐进交付层（边缘权重 vs 应用 flag vs 两者）  
8. 单体流水线 vs 多服务独立 deploy  
9. 变更冻结 / 变更日历  
10. 残壳 settled：A 恢复先验 vs B greenfield  

## Inconsistency heuristics

- 宣称高部署频率却每次生产需长签核链且无自动化证据  
- canary 无退出条件 / 无指标门  
- 「IaC」但 prod 仍以控制台为准  
- 回滚承诺覆盖 DB 破坏性迁移却无正向兼容策略  
- 用应用 flag 替代流水线回滚且无 ops kill  
- Weakest 只谈工具链，不谈 MTTR / 变更失败率  
- settled 残壳 + delta「先前无 Decision → add」  

## Skills composed prefix

`cn-delivery-*`（编排器记为 `cn-delivery-design`）
