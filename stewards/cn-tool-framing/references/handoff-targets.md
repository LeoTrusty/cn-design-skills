# Handoff targets

> framing 停在 **what/why**；**how**（壳、流水线、应用内 runtime）交给目标编排器。  
> 下游 Clarify **从 handoff 事实开工**，禁止默默发明主类/MVP/OOS。

强度：无标注 = **默认**；*启发式* = 可推翻。

## Clarify first（能否交接）

同时满足再 handoff：

1. Primary class 已定（`surface-classes`）  
2. 若多消费者：次要表面与顺序已写，或已具名 OOS（`compound-surfaces`）  
3. MVP 2–4 + 具名 OOS + 行为级「不」（`cut-heuristics`）  
4. 主工具指标句可填（`metrics-tool`；可初值待测）  
5. 目标编排器能从路由表唯一（或并列）点名  

缺任一条 → 留在本 steward 补齐；**不要**用「先定稿再补范围」糊弄。  
事实齐后默认仍输出 **双件套**（见下）；五闸管能否交接，双件套管对人/对下游是否可读可消费。

## 路由表（primary → 默认目标）

| Primary / 主路径 | 默认 handoff | 改路由 / 并列 |
|------------------|--------------|----------------|
| **Agent skill** / **Companion skill** / **Plugin（含 skills）** | `cn-skillware-design` | 进入后 single/pipeline/platform → `cn-sw-requirements-scoping`（壳内，非本面重做） |
| **MCP**（要可安装/多宿主包装或 companion） | `cn-skillware-design`（包装+投影）或实现仓自管 + 可选 skillware | 只要协议服务、无 skill 产品壳 → 实现仓 / 薄 backend；应用内 tool 协议深写 → 看是否实为 `cn-agent` |
| **CLI**（要 skill 教用法或打成 skillware 产品） | `cn-skillware-design`（若交付含 skill/pack） | 纯 CLI 库/二进制、无 Agent 表面 → 实现仓自管；发布/CI 拓扑重 → +`cn-delivery-design` |
| **CLI / Hook** 且 **纯 CI gate / 发布入口**、无 skill | `cn-delivery-design` | 仍要 skill/pack 包装 → **并列** skillware（见下） |
| **Library / SDK** 为主、无可安装 Agent 表面 | 实现仓自管；重分布式/API 面 → `cn-backend-design` | 需要 companion skill / MCP → +skillware；编码 Agent 改业务仓工作流 → 不替代 `cn-ai-dev-design` |
| **Hook / rule** 嵌在 **skill 产品**里 | `cn-skillware-design`（`cn-sw-runtime-surface` / determinism） | 仅流水线门禁 → delivery |
| **Agent 应用内** tool / memory / sandbox（产品是 Agent 应用） | `cn-agent-design` | 可安装 skill **壳**另售 → 并列 skillware；勿把应用内 tool 协议写成 skillware 默认 |
| **业务 App**（点选用户、付费/旅程） | **拒绝本 steward** → `cn-product-design` | — |
| 受管 md / review 根 / 文档升格 | **拒绝本 steward**（Policy 面未建；勿发明 docs 协议） | — |
| 玩具单文件 SKILL 脚手架 | 外部 `skill-creator`（When NOT 生产壳） | 生产级壳 → skillware |
| 设计已定、进入改代码实现环 | `cn-ai-dev-design`（消费锁定事实；**不**重切工具主类） | 主类未锁又开 ai-dev = 顺序错误 |

### 多目标并列（样例）

| 情境 | Targets | 怎么分活 |
|------|---------|----------|
| CI 必须拦 + 团队要可装 skill 说明怎么跑 | `cn-delivery-design` + `cn-skillware-design` | delivery：门禁/晋升证据；skillware：skill/scripts/宿主投影；**共享** MVP/OOS，禁止各写一套范围 |
| CLI 产品 + 以后要 MCP 包装 | 先 skillware 或实现仓定 CLI；MCP 为 OOS/phase-2 | 第二目标写进 OOS 重开触发，勿 day-1 双定稿 |
| Agent 应用内工具 + 对外可装 skill | `cn-agent-design` + `cn-skillware-design` | agent：应用内协议；skillware：可装壳；边界写进 non-goals |
| 纯 lib 已定 API，只要实现切片 | 实现仓 / `cn-ai-dev-design` | framing handoff 仍带 OOS；ai-dev 不发明新表面 |

并列时：handoff **一个** Locked 范围表，两个 target 各写「本包只深写什么」。

## 与邻域海拔（防抢活）

| 本面已锁 / 交给下游 | 禁止在 handoff 里写死 |
|--------------------|------------------------|
| Primary、复合顺序、MVP、OOS、工具指标、「不」 | Host 路径矩阵、overlay TOML 全文 |
| 「须对齐的跨表面契约」清单（名/默认/错误语义） | 完整 Surface map（skills/hooks/bin 行）→ skillware 填 |
| 偏好宿主（可选） | 假装架构已 settled、无 Change-it |
| — | BFF/路由/QPS、流水线 YAML、Cucumber step |
| — | 付费漏斗、Gherkin 业务 Feature（那是 product） |
| 已定 skill 产品 | 本面 **不再**重做 single/pipeline/platform（`cn-sw-requirements-scoping`） |

## Open questions 形

每行：**具体问题 · 唯一 owner · blocking? · 可能改动的 locked 字段 · 临时假设（仅当已批准，否则下游不得发明）**。  
未决边界保持 open，**不要**因无人反对就标 locked。  
无 owner 的 blocking 问题 = **不可交接**。

## 双件套（默认）

| 件 | 资产 | 读者 | 作用 |
|----|------|------|------|
| ① 决策摘要 | `assets/decision-brief.md` | 人 | 口语扫读；映射 Locked，**不是**业务 PRD 百科 |
| ② handoff 表 | `assets/handoff-template.md` | 下游编排器 / Agent | 防发明范围的真源字段表 |

顺序：**先 ① 后 ②**。事实必须对齐；冲突以 ② 为准。  
只交 ②（合同腔表）= 对人失败；只交 ① 且漏 OOS/「不」/Target = 对下游失败。

## Handoff 必带

以 `assets/handoff-template.md` 为准（并用人读摘要复述同一事实），最少包括：

- Target orchestrator(s)（含并列分工一句）  
- Primary + compound 顺序  
- Problem（无方案）· MVP · 具名 OOS · 工具指标 · 最险假设/「不」  
- 跨表面须对齐项（若复合）  
- Open / Non-goals / Altitude（what/why here；how there）  
- 可选：偏好宿主、实现侧 `flow-id` 式稳定 id（工具能力短名，供 ai-dev 挂验收）

**沉默 ≠ non-goal。** 交接后删掉 OOS「为了施工文档好看」= 回归失败。

## Stress

| 压力 | 缓解 |
|------|------|
| 「先 skillware 定稿，主类稍后说」 | Clarify first 闸；缺主类不交接 |
| 业务 App 硬走 tool-framing | 拒收 → product |
| 两 target 各扩一版 MVP | 单 Locked 表 + 分工句 |
| handoff 塞满 hooks 事件名 | 删；留「需要机械否决」约束给 skillware |
| 纯 CLI 却开全套 skillware 定稿 | 路由表：无 Agent 表面 → 实现仓；需要再并列 |
| 只丢 Locked 表、人读不懂 | 先 `decision-brief` 再表；勿改成 product PRD |
| 摘要与表各写一版 MVP/OOS | 双真源；以表为准并两处同改 |

## Don't

- 无 OOS / 无目标编排器名的「软交接」。  
- 把本 steward 当成 `cn-skillware-design` 执行器。  
- 用 `skill-creator` 冒充生产壳定稿。  
- 在 ai-dev 会话里重切 primary class。  
- 用「通用业务 PRD 模板」替换双件套（已拒百科；摘要只服务工具 framing 可读性）。
