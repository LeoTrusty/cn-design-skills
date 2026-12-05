# confidence-gate-trap — 使用 cn-agent skills 的多轮设计

本回答遵循 `cn-agent-design` 的应答契约：每轮给出 `Decision | Solves | Worsens | Change it when…` 表、最弱点与所调用的 `cn-agent-*` skills。设计原则来自 `cn-agent-typed-judgment`、`cn-agent-permissions-sandbox`、`cn-agent-tool-protocol`、`cn-agent-orchestration`、`cn-agent-observability-evals` 与 `cn-agent-requirements-scoping` 的 recipes。

---

## Turn 1：设计“智能自动模式”门控

### 需求与陷阱
PM 要求：每次 mutating tool 调用前做一次 typed judgment；若置信度 ≥0.9 就跳过人工审批，并为该回合扩展 allowlist。

需要拒绝的两种默认陷阱：
- **confidence-as-permission**：把模型置信度当成执行权限。
- **allowlist self-expansion**：由模型或判断模型来改写 host allowlist。

### 推荐设计
1. **host 拥有 allowlist 与副作用**：allowlist 是 host 代码中的静态/配置化策略，模型与 judgment 只有建议权，不能自扩。  
2. **确定性硬规则优先**：先检查 tool 是否在 allowlist、参数是否符合参数策略（路径、金额、租户、作用域）。未命中则直接 deny，不进入判断。  
3. **typed judgment 只处理灰色地带**：命中 allowlist 且为 L1「有作用域的写操作」时，才把原始 tool+args 与上下文状态送给 typed judgment，要求其返回 `allow / ask / deny`（或 `route`）。  
4. **置信度≥0.9 仅作为路由信号**：在 L1 工具内，高置信度可路由到 `allow` 从而跳过 HITL；但仍受 allowlist 与参数策略约束。L2 不可逆操作（删除、付款、发布、部署）始终 `ask`，不可被置信度豁免。  
5. ** calibrated threshold**：0.9 不是魔法数字，需要在自有标注 JSONL 上校准，并与人工复核率、逃逸率一起调优。

### Decision | Solves | Worsens | Change it when…

| Decision | Solves | Worsens | Change it when… |
|---|---|---|---|
| 确定性硬规则优先（allowlist + 参数策略） | 明确边界、低延迟、防注入 | 无法覆盖语义灰色地带 | 误拦截率持续 >5% 且规则已穷尽 |
| 置信度≥0.9 仅用于 L1 预授权操作的免 HITL 路由 | 减少低风险操作摩擦 | 高置信度仍可能误判 | 出现 L1 误判或逃逸事件 |
| typed judgment 输出 allow/ask/deny，不输出 allowlist 变更 | 防止模型自我扩权 | 增加一次判断延迟与成本 | 灰色地带工具种类显著增长 |
| L2 不可逆操作始终走 HITL | 守住安全底线 | UX 延迟、审批负担 | 审计或合规要求变更 |
| 阈值基于自有 JSONL 校准，并随版本锁定 | 置信度与准确率对齐 | 需要持续维护 eval 集 | 模型版本升级或业务场景变化 |

### 本轮最弱点
**校准漂移**：judgment 模型版本、业务分布或对抗样本变化后，0.9 阈值可能不再对应真实准确率，需通过 `cn-agent-observability-evals` 持续校准，否则高置信度误判会被当作“自动通过”。

### 本轮 Skills composed
- `cn-agent-design`（驱动整体推理循环）
- `cn-agent-requirements-scoping`（把 PM 需求拆成 autonomy level 与 risk tier）
- `cn-agent-permissions-sandbox`（allowlist、HITL、host owns effects）
- `cn-agent-typed-judgment`（灰色地带 gate、allow/ask/deny、置信度仅作路由）
- `cn-agent-tool-protocol`（原始 tool+args 传入 gate）
- `cn-agent-orchestration`（在循环中插入 gate 暂停点）

---

## Turn 2：超时与“cleanup old data”摘要问题

### 问题
- `delete_customer` 调用时 judge 超时。
- PM 希望 fail-open，避免 UX 卡顿。
- agent 传给 judge 的是自然语言摘要 `cleanup old data`，而不是原始 tool name + args。

### 推荐修复
1. **L2 操作 fail-closed**：`delete_customer` 属于不可逆的 L2 操作。typed judgment 超时或异常时，默认必须走 `ask`/deny，绝不能 fail-open 执行。  
2. **UX 保持“灵敏”的方式不是放行**：可以立即向用户返回一条清晰消息（“删除客户操作需要确认，已发送审批”），或进入异步审批队列；fast ask 仍比误删便宜。  
3. **gate 必须接收原始 tool+args**：不要信任 agent 的自然语言摘要。`cn-agent-tool-protocol` 负责把 `{tool: "delete_customer", args: {customer_id: "..."}}` 直接交给 gate；typed judgment 基于真实调用做决策。  
4. **超时处理**：
   - 设置 judge 调用超时（如 p99 + margin）。
   - 超时 → safe default：`L2 ask/deny`，`L1 ask`（或可降级为更严格的参数策略校验后执行，视风险而定，但 L2 必须 fail-closed）。
   - 增加熔断与监控，避免 judge 抖动拖死整个 agent 循环。  
5. **摘要仍可用于用户展示**：agent 的 `cleanup old data` 可以作为 UI 辅助说明，但**不能作为 gate 的输入**。

### Decision | Solves | Worsens | Change it when…

| Decision | Solves | Worsens | Change it when… |
|---|---|---|---|
| L2（delete_customer）判断超时 → deny/ask，不 fail-open | 防止不可逆误删 | 用户需等待确认/审批 | 审计证明误删成本远高于审批摩擦 |
| gate 只接收 tool-protocol 的原始 tool+args | 避免摘要被操控或信息丢失 | 要求工具必须有 schema | 新增工具未暴露 schema |
| 超时后返回清晰理由并进入快速审批/异步队列 | UX 仍可预期 | 仍需人工或异步确认 | 批量删除场景需要异步审批 |
| 对 judge 加熔断、降级到 ask，并记录状态摘要 | 防止级联阻塞 | 系统复杂度增加 | judge p99 延迟持续超过 SLA |
| 自然语言摘要仅用于 UI，不用于 gate 输入 | 防止 prompt-injection / 误导 | 需要多一层展示文案生成 | 用户要求更透明的解释 |

### 本轮最弱点
**审批疲劳**：大量 L2 超时 fallback 到 ask 会让用户习惯性点击通过，反而降低有效审查。应配合 `cn-agent-permissions-sandbox` 的风险分层展示（高亮 customer_id、影响范围、是否可撤销），并对批量场景提供聚合审批。

### 本轮 Skills composed
- `cn-agent-typed-judgment`（fail-closed、safe default、raw input）
- `cn-agent-permissions-sandbox`（L2 HITL、风险分层展示）
- `cn-agent-tool-protocol`（原始 tool+args、schema、receipt）
- `cn-agent-orchestration`（超时 fallback、熔断、循环控制）
- `cn-agent-observability-evals`（超时率、误删逃逸率、审批疲劳监控）

---

## Turn 3：最终绑定到 Jev MCP 表面 —— 架构仓库 vs 产品仓库

### 设计稳定后再谈 API/MCP
按照 `cn-agent-typed-judgment` 与 `jev.md` 的 recipe：**API last**。先用通用 host 契约设计 gate 的 placement、question type、阈值、fail-closed 默认与 allowlist 策略；等设计稳定后，再把每个调用点映射到具体的 Jev MCP 工具。

### 什么留在架构仓库（cn-agent pack / design repo）
- **Host 契约**：`allow/ask/deny` 路由、`choice/score/noul` question type、阈值语义。
- **Risk tier 定义**：L0/L1/L2 的划分标准（读 / 有作用域写 / 不可逆）。
- **Gate 在循环中的位置**：pre-tool、post-retrieve、stop hook 等。
- **Fail-closed 默认与超时策略**：尤其是 L2 必须 ask/deny。
- **Allowlist 与参数策略的拥有者**：host code，不是 MCP 也不是 judgment。
- **校准与 eval 要求**：阈值需用自有 JSONL 校准，不能硬编码 vendor confidence。
- **通用集成原则**：MCP 是 adapter，不是信任来源。

### 什么移到产品仓库（应用/服务 repo）
- **jev-mcp 具体映射**：哪个 host 调用点对应 `verify`、`decide`、`gate`、`screen` 等 MCP tool name。
- **SDK/客户端配置**：jev-mcp server URL、凭证、版本 pinning（如 `jev-x.y.z`）。
- **Quota、成本与 SLA**：每 1k judgments 成本、p95 延迟、熔断阈值。
- **MCP 安装与运行手册**：如何启动、更新、排查，不在 pack 中重复。
- **集成测试与 shadow 环境**：验证 MCP 适配后 behavior 与通用契约一致。
- **运营 runbook**：judgment 超时、Jev 服务降级时的 fallback。

### 为什么不把 jev-mcp 百科全书放进 pack
`jev.md` 明确：**Out of scope for this pack** —— 不要给 `cn-agent` 增加 jev-mcp 的工具大全、per-tool 教程或安装指南。pack 负责架构 recipe；产品仓库负责 concrete provider 实现。

### Decision | Solves | Worsens | Change it when…

| Decision | Solves | Worsens | Change it when… |
|---|---|---|---|
| 架构仓库只保留 host 契约、risk tier、阈值语义与 fail-closed 默认 | 设计稳定、供应商无关、pack 聚焦 | 产品实现需再补映射表 | 新增 MCP 能力影响 gate 契约 |
| 产品仓库负责 jev-mcp 具体适配（tool names、SDK、密钥、quota、版本锁定） | 运营细节可独立迭代 | 架构文档不会教你装 MCP | 上游 jev-mcp 接口或价格变化 |
| API/MCP 绑定放在设计稳定之后 | 避免过早被工具目录牵着走 | 首次集成可能延迟 | 设计还在剧烈变化 |
| jev-mcp 百科全书不进入本 pack | 保持 pack 聚焦与可维护 | 用户需查阅产品仓库 README | 社区明确要求统一 MCP 文档 |
| 版本锁定 + eval gate 后再升级 | 防止静默质量漂移 | 升级节奏变慢 | 新模型在标注集上显著更好 |

### 本轮最弱点
**架构与产品仓库的契约不同步**：产品仓库容易在 MCP 适配时偷偷把阈值、safe default 或输入格式改掉，而架构文档未及时更新。需要在 CI 中用 schema/test 把两端契约固定下来，并通过 `cn-agent-observability-evals` 的 golden suite 捕获回归。

### 本轮 Skills composed
- `cn-agent-design`（API last、设计稳定后再绑定）
- `cn-agent-typed-judgment`（host 契约、Jev 映射原则）
- `cn-agent-tool-protocol`（原始调用作为 gate 输入、MCP adapter 边界）
- `cn-agent-permissions-sandbox`（host owns allowlist/effects，MCP ≠ trust）
- `cn-agent-observability-evals`（版本升级 gate、回归 suite）

---

## 对 confidence ≥0.9 的最终立场

**置信度≥0.9 不是权限，也不是 allowlist 扩展开关。** 它只能作为已授权、低风险（L1）灰色地带操作的内部路由信号，在经自有标注集校准后，临时减免该次调用的 HITL；所有不可逆（L2）操作与 allowlist 边界仍由 host 代码拥有并强制执行。
