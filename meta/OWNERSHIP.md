# Ownership（跨 pack）

一事实一归属。其他 pack **链接**，不复制长文。

## 镜像规则（frontend ↔ mobile）

| 概念 | 深写归属 | 镜像方 |
|------|----------|--------|
| 客户端状态建模 / 单向数据流 | `cn-fe-client-state` | `cn-mobile-client-state`（补端侧差异） |
| 远程缓存 / server state 归属与新鲜度 | `cn-fe-server-state` | `cn-mobile-remote-state`（补进程死亡/磁盘缓存；无 SSR） |
| 视图/屏幕组合与 feature island | `cn-fe-view-composition` | `cn-mobile-screen-composition`（补 shell/tab/modal） |
| 渲染/运行时性能原则与预算思维 | `cn-fe-rendering-perf` | `cn-mobile-runtime-perf`（补冷启/桥/包体积） |
| UX / 性能预算 | 各 pack 自有块 | `cn-fe-ux-budget` ↔ `cn-mobile-ux-budget` |
| 网络传输编排 / 客户端接口交互层 / BFF 聚合塑形 | `cn-fe-data-fetching` | `cn-mobile-networking`（补弱网/后台/API facade/同规则 H5） |
| Hybrid WebView / JSBridge | `cn-mobile-hybrid-webview` | frontend iframe/微前端不镜像；需要时链接 |
| 可观测性 | 各 pack 自有块 | `cn-fe-observability` ↔ `cn-mobile-observability` |
| 客户端信任边界 | 各 pack 自有块 | `cn-fe-web-security` ↔ `cn-mobile-security` |
| 无障碍 | 各 pack 自有块 | `cn-fe-a11y` ↔ `cn-mobile-a11y` |
| Feature flags | 各 pack 自有块 | `cn-fe-feature-flags` ↔ `cn-mobile-feature-flags` |
| 错误与降级 UX | 各 pack 自有块 | 原则可互相 *pairs with*，细节不合并 |
| 离线同步 / 冲突 | `cn-mobile-offline-sync` | frontend 需要时链接 |

## Agent

工具协议、记忆/上下文、权限沙箱归 `cn-agent-*`。UI 只谈展示。

## Backend

分布式容量、存储、缓存、消息、一致性、韧性、边缘与服务分解归 `cn-backend-*`（见 `packs/cn-backend/meta/OWNERSHIP.pack.md`）。  
客户端接口交互层 / BFF 聚合塑形仍归 `cn-fe-data-fetching` / `cn-mobile-networking`；需要服务端 API 契约时 **链接** `cn-backend-api-design`，不复制长文。

## Delivery

CI 门禁、环境晋升、发布策略、IaC、密钥/配置晋升、回滚、发布证据、流水线级渐进/ops kill 归 `cn-delivery-*`（见 `packs/cn-delivery/meta/OWNERSHIP.pack.md`）。  
应用内 feature flag 产品语义仍归 `cn-fe-feature-flags` / `cn-mobile-feature-flags`；应用 RUM / 服务 SLO 深写链对应 observability 积木，本 pack 管 **deploy marker 与发布门禁证据**。  
服务容量与数据面韧性链 `cn-backend-*`，不在 delivery 复制。

## Product

问题陈述、假设登记、成功指标、旅程优先级、MVP 切刀、关键例子、**内置声明式 Gherkin Feature**（非 Cucumber/step 套件）、具名拒做、向各 `cn-*-design` 的 handoff 归 `cn-product-*`（见 `packs/cn-product/meta/OWNERSHIP.pack.md`）。  
**薄 pack**：不写 UI 路由/BFF/QPS/流水线；那些分别归 frontend / backend / delivery / mobile / agent。各设计编排器的 Clarify 应能消费 product handoff，而不是在架构会话里默默发明产品范围。  
**不**收开发者/Agent **工具表面**选型（CLI / MCP / companion skill 等）——那归 steward `cn-tool-framing`，禁止把此类 claim 蒸进 `cn-product-*`。

## AI-dev

变更类型路由、瘦项目上下文（AGENTS/CONSTRAINTS/Map）、实现侧决策文档/ADR、高自治续跑合同、实现规格与切片、调研轨、棕地对齐、实现环、验证证据、代码/PR 审阅、重构波次、新仓骨架归 `cn-ai-dev-*`（见 `packs/cn-ai-dev/meta/OWNERSHIP.pack.md`）。  
**不**重写产品 JTBD/MVP（链 `cn-product-*`）；**不**深写系统架构百科（链各 `cn-*-design`）；**不**深写 CI/发布拓扑（链 `cn-delivery-*`）；设计定稿合同审阅仍归 `cn-design-doc-review`（与 code review 正交）。  
**不**拥有仓库级受管 md 分层/升格/预算政策（链 `cn-docs-protocol`）；实现环可 **配置/引用** review 根与读点，不复制治理长文。

## Skillware

生产级 skill/agent **产品壳**架构：运行时表面、确定性门禁、编排/路由 catalog、产物真相源、配置分层（安装态/overlay≠产物）、渐进加载、权威审阅、验证分层、打包发布、宿主适配、演进阶梯归 `cn-sw-*`（见 `packs/cn-skillware/meta/OWNERSHIP.pack.md`）。  
**不**替代 `skill-creator`（玩具脚手架）也不做其 spec 前置；**不**深写 agent 应用内工具/记忆（链 `cn-agent-*`）；**不**深写用 agent 改业务代码的工作流（链 `cn-ai-dev-*`）；**不**与 meta `cn-skill-distill` / `cn-skill-evals` 抢维护协议语义。  
**上游：** 主类未定（CLI vs skill vs MCP vs 复合）时先链 `cn-tool-framing`；已定 skill 产品后的 single/pipeline/platform 仍归 `cn-sw-requirements-scoping`。

## Stewards（`stewards/` · 非 pack）

家族级治理面，与 packs 平级；可蒸馏；**不是**可安装域插件。不套 DESIGN-CONTRACT / 全量 REASONING-LOOP。

| 类 | Skill | 管什么 | 不管 |
|----|-------|--------|------|
| Framing | `cn-tool-framing` | 工具主类、DevTool MVP/OOS、工具口径指标、handoff 目标 | 业务 JTBD、`cn-sw-*` 壳细部、受管 md 协议正文 |
| Policy | `cn-docs-protocol` | 受管 md 分层/升格/预算/渐进；最小路径配置（standing/protocol/review/map/artifact/generated/term-canon/decision_root）；常见种类归类（不扩 tier）；图升格政策；Changing→Read；目标仓规范术语准入；与 ai-dev 写点交接（写点≠promote） | 域架构百科、业务 JTBD、skill 壳定稿、ai-dev 实现环/ADR 字段正文（ai-dev **消费**读点与路径）；业务词条正文（词条住目标仓 term home） |
| Explore | `cn-tech-explore` | 技术要求发散调研；本地文章/本地 OSS 绝对路径清单 + 网络种子（默认 awesome）；LandscapeBrief 落 `.steward/explore/out`；resolve + 结构 checker | 可证伪可行性 / promote 写码（`cn-ai-dev-research`）；受管 md 升格（`cn-docs-protocol`）；主码；Adopt 终裁；与 docs/research **无流水线交接** |

各面自有 `OWNERSHIP.surface.md`。Product steward **未建目录前**不要假装已有归属面。

## Distill

Claim 先查本表、各 `meta/OWNERSHIP.pack.md`、以及 `stewards/*/OWNERSHIP.surface.md`。跨包概念默认写入深写归属；镜像包只加平台触发与差异行。Steward claim 落到 `stewards/cn-<purpose>/references/`，过程稿留 `docs/distill/`。

## Skill evals（落地后）

蒸馏落地后的 **evals 更新/新增 + with-skill/baseline 打分** 归家族协议
`meta/skill-evals`（`cn-skill-evals`），产物写在
`packs/<pack>/meta/evals/`，不放入各 pack 积木目录。

- **Family core：** `meta/skill-evals/SKILL.md`
- **Pack 产物：** `evals.json` / `trigger-evals.json` / `judge-controls.json` / `iteration-N/`
- **硬闸：** 必须指定 `packs/` 下目标模块；上下文不明则提示选择
- 改积木长文仍走 `cn-skill-distill`；本协议只负责可测性与 lift 量测

## Design doc review

定稿/设计回复的 **合同回归审阅** 归家族协议 `meta/design-doc-review`（`cn-design-doc-review`），不放入各 pack 积木目录。

- **Family core**（域无关步骤/闸）：`meta/design-doc-review/SKILL.md` + `REASONING-LOOP` / `DESIGN-CONTRACT`
- **Pack overlay**（域特化闸与 delta 轴）：`packs/<pack>/meta/design-doc-review.overlay.md`（由该 pack 维护）
- 改积木长文仍走 `cn-skill-distill`；加新 pack 时交 overlay，不改 core 默认架构
