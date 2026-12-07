# Validate — cn-delivery distill r1

> 协议：`meta/skill-distill/SKILL.md`。PACK=`cn-delivery`。allow-new-block = **no**。  
> 检索：kimi-webbridge session `distill-cn-delivery-20260307`；候选 **329** URL → 深读 **120** 页。  
> 原料：`sources-r1.md` / `visited-urls.md` / `_read_notes.jsonl` / `_url_clean.json`。  
> 博客与面试文是原料不是权威。用户已确认 **「直接落地」**（仍保留本 Validate 表）。

## 加深优先（与 README 对齐）

1. `cn-delivery-dora-budget` + `cn-delivery-env-promotion` + `cn-delivery-ci-gates`
2. `cn-delivery-release-strategy` + `cn-delivery-rollback`
3. `cn-delivery-progressive-delivery` + `cn-delivery-observability`
4. `cn-delivery-iac` + `cn-delivery-secrets-config`

## Validate

| Claim（决策句） | 裁决 | Strength | Route / Landing |
|-----------------|------|----------|-----------------|
| DORA 先拆 **吞吐**（部署频率、变更前置时间）与 **稳定**（变更失败率、恢复时间）；数字必须能倒逼流水线/发布形态，禁止无来源假精确收紧 | ACCEPT | 默认 | `cn-delivery-dora-budget`（已有骨架；补吞吐/稳定二分 + 倒逼表） |
| 变更前置时间默认量 **commit（进版本控制）→ production**；若团队另定义「idea→launch」须在 Clarify 具名，禁止 silently 混用 | ACCEPT | 默认 | `cn-delivery-dora-budget` Clarify |
| DORA 当前研究含 **deployment rework rate**（因事故引出的计划外部署占比）——可作第五对话指标；未测则标「初值待测」，勿当 vanity 榜 | ACCEPT | 可选 | `cn-delivery-dora-budget` Numbers |
| **禁止用 DORA 给平台工程团队打绩效分**；平台团队看启用率/自助路径/卸载手工门，应用团队才背吞吐与稳定 | ACCEPT | 默认 | `cn-delivery-dora-budget` When NOT + `cn-delivery-scaling-evolution` |
| 加速合并时必须以 **回滚率 / 事故率** 作护栏：人工评审时间下降而回滚率上升 = 只是把成本挪到修复 | ACCEPT | 可选 | `cn-delivery-ci-gates` + link `dora-budget` |
| 门禁分 **CRITICAL（fail-closed，阻断晋升）** 与 **WARN（告警不阻断）**；把「看看报表」当成门禁不算 | ACCEPT | 默认 | `cn-delivery-ci-gates` Options / How-to |
| Required checks 必须钉在 **正确 SHA / 受保护分支**；绿流水线 ≠ 生产授权 | ACCEPT（已有精神） | 默认 | `cn-delivery-ci-gates` Stress 强化 |
| Flake 风暴下「全量 required」会杀掉部署频率——先隔离/quarantine flake，再收紧必过套件 | ACCEPT | 启发式 | `cn-delivery-ci-gates` Stress |
| Progressive delivery = 降低 **blast radius**，并把 **部署（代码进环境）** 与 **发布（用户暴露）** 解耦 | ACCEPT | 默认 | `cn-delivery-progressive-delivery` Purpose |
| Canary/灰度必须同时具备：流量/人群切分规则、观察指标、**退出条件**、失败时的 **自动或一键回滚**；缺退出条件的 canary = 慢全量 | ACCEPT | 默认 | `cn-delivery-progressive-delivery` + `cn-delivery-rollback` |
| 发布形态选型：滚动（容量友好/短暂混合版本）· 蓝绿（双倍容量、切流快）· 金丝雀（小流量验、需分析窗）——按 blast radius 与 `dora-budget` 选最便宜够用的 | ACCEPT | 默认 | `cn-delivery-release-strategy` Options/Trade-offs |
| 蓝绿「瞬时回切」前提是 **空闲环境仍健康且配置同源**；容量不足时不得假装 BG 是默认 | ACCEPT | 默认 | `cn-delivery-release-strategy` Stress |
| Analysis（预晋级/后晋级）应用客观 SLO 类信号（错误率、延迟、业务成功指标），禁止只靠「感觉正常」 | ACCEPT | 默认 | `cn-delivery-progressive-delivery` + `cn-delivery-observability` |
| 回滚单位必须声明：artifact digest / 配置修订 / 流量权重；并具名 **forward-fix only**（破坏性迁移等） | ACCEPT（已有骨架） | 默认 | `cn-delivery-rollback` 加深 Dos/Clarify |
| 指标超阈的 **auto-rollback** 与抖动指标之间要有滞回/确认窗，否则 flappy 回滚会抬高 CFR | ACCEPT | 启发式 | `cn-delivery-rollback` Trade-offs |
| 环境晋升：stage≠prod 配置漂移是一等压力；热修若绕过晋升路径必须留下可审计痕迹或事后合入 | ACCEPT（已有） | 默认 | `cn-delivery-env-promotion` Stress |
| GitOps/期望状态：生产变更默认经 **声明式期望状态 + 晋升策略**；手工 kubectl 补丁是压力场景不是默认路径 | ACCEPT | 默认 | `cn-delivery-iac` + `cn-delivery-env-promotion` |
| IaC 状态/漂移：无远端状态与 drift 检测则「可重复基础设施」不可信 | ACCEPT | 默认 | `cn-delivery-iac` Stress |
| 密钥不得进 Git 明文；K8s Secret 单靠 etcd 不够当中心真相——集中密钥仓 + 注入/短租约/轮换 | ACCEPT | 默认 | `cn-delivery-secrets-config` Options |
| 配置与密钥 **分晋升**：密钥轮换失败不得与业务镜像回滚绑死成同一不可拆动作（除非 Clarify 声明） | ACCEPT | 启发式 | `cn-delivery-secrets-config` + `rollback` |
| 发布证据：每次晋级/切流留下 deploy marker（版本、时间、操作者、分析窗结果），供 CFR/MTTR 归因 | ACCEPT | 默认 | `cn-delivery-observability` |
| 交付面 kill switch（切流权重/停晋级）与应用内 feature flag **分属两平面**；产品语义链 `cn-fe/mobile-feature-flags`，本 pack 不深写实验分桶哈希 | ACCEPT | 默认 | `progressive-delivery` When NOT + ownership link |
| 前端哈希分桶/SSR 模板灰度实现细节 | REJECT | — | 归 frontend；只保留「流量面 vs 应用面」边界 |
| Obsidian vault / 笔记库 Agent 规范 | REJECT | — | 与 delivery 无关噪声 |
| RAGAS/DeepEval 当通用 CI 门禁教程 | EVAL-ONLY / 弱 REJECT | — | 可作「断言门禁」例子，但不进 delivery 默认配方 |
| 边缘设备 OTA（固件+模型分层） | REJECT（越界） | — | 非本 pack；若产品触达可另开任务 |
| 背诵整站 Jenkins/Docker 安装步骤、面试百科清单 | REJECT | — | 不改变设计决策 |
| 强制每团队对齐 DORA elite 档数字 | REJECT | — | 违反「初值待测 / 禁假精确」 |
| 把应用内 A/B 产品实验默认写成发布策略必选项 | REJECT | — | 与 canary 混淆；实验归 flag 语义 |

## Landed（2026-12-07，用户确认直接落地）

| Skill | 改动 |
|-------|------|
| `cn-delivery-dora-budget` | 吞吐/稳定二分；commit→prod Clarify；rework 可选；禁平台团队 DORA 打分；回滚率护栏 |
| `cn-delivery-ci-gates` | CRITICAL/WARN；SHA 钉扎；flake quarantine；回滚率护栏；完整 Component 合同段 |
| `cn-delivery-release-strategy` | rolling/BG/canary Options+Trade-offs；容量与混合版本 Stress |
| `cn-delivery-progressive-delivery` | deploy≠release；canary 四件套；双控制面；link FE/mobile flags |
| `cn-delivery-rollback` | 回滚单位；forward-fix；auto-rollback 滞回；密钥动作可拆 |
| `cn-delivery-observability` | deploy marker 默认字段；分析信号；link-out RUM/SLO |
| `cn-delivery-env-promotion` | 期望状态 happy path；漂移；热修审计；stop-the-line 覆盖 auto |
| `cn-delivery-iac` | desired state；remote state+drift 闸；clickops break-glass |
| `cn-delivery-secrets-config` | 中心密钥+注入；与镜像回滚默认解耦 |
| `cn-delivery-scaling-evolution` | 平台团队启用率/自助指标（非 DORA 排行） |
| `cn-delivery-design` | Guardrails 对齐上述默认句 |
| `references/providers/generic.md`（上列 Component） | 写入 vendor-neutral 默认句 |

不新建积木。未新增平台 provider 文件（P2 留待真实项目）。未 commit。

## 邻域不回归（本轮自检）

- Orchestrator Answer contract / Heading provenance / overlay：**保留**。
- 未把前端哈希分桶 / SSR 灰度写进 generic delivery。
- 应用 RUM / 服务容量仍 **链接** 对应 observability / backend。
- REJECT / EVAL-ONLY 行未进正文。
- allow-new-block=no 遵守。

## 检索备注

- 微信公众号：搜狗微信与 Google `site:mp.weixin.qq.com` 本轮均未抽出可用结果（空页/风控）；未计入深读。
- daemon 提示可升级：`kimi-webbridge upgrade`（当前 v2.0.39 → v2.0.40）；未自动升级。
