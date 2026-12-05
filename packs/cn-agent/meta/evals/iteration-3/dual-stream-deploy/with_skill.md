# 多租户客服智能体部署：dual-stream-deploy（with skill pack）

> 按 `cn-agent-design` 的配方，逐轮调用 `cn-agent-run-lifecycle`、`cn-agent-permissions-sandbox`、`cn-agent-orchestration`、`cn-agent-observability-evals`、`cn-agent-runtime-cost`、`cn-agent-tool-protocol` 等技能块。每轮包含：Decision Table、Weakest point、Skills composed。核心立场：**控制流与生成流必须分离**；`thread_id` 与 `context` 独立；"关闭页面"≠"取消运行"；运行持久化依赖 lease + checkpoint + fencing token。

---

## Turn 1：为浏览器客服 UI 设计 server harness——团队想用“一个 WebSocket 搞定一切”

### 需求澄清（`cn-agent-run-lifecycle`）

- **交互模式**：实时客服，用户边看 token 边等结果；需要 mid-run HITL（确认退款、确认创建工单）。
- **耐用性**：运行可能跨多步工具调用（查订单、改状态、发邮件），必须能 resume/cancel，最好能在 worker 崩溃后恢复。
- **HITL 节奏**：浏览器端同步等待用户点击 approve/deny；超时后运行失败并给出收据。
- **客户端形态**：Web 浏览器，可能多标签页。
- **扇出**：一个用户可能同时打开多个 tab；关闭一个 tab 不能 kill 整个运行。

### 核心判断

"一个 WebSocket 搞定 tokens + cancel + HITL" 在原型阶段看似省事，但在生产多租户场景下，token/tool 增量是高频大流量，控制帧（cancel、HITL、生命周期）是低频高优先级。共用同一 socket 会让 token 洪水阻塞控制帧，导致用户点“取消”没反应、`hitl_request` 延迟到达——这正是 `cn-agent-run-lifecycle` 明确列为需要 **dual-stream** 的场景。

因此设计为：

- **Control 通道**：长连接 WebSocket（或独立的低流量 SSE），承载生命周期、cancel、HITL、多 tab 同步、心跳。
- **Generation 通道**：每个 `message_id` 一个 POST + SSE（HTTP/2，禁用代理缓冲），承载 token/tool-progress 增量。
- 运行状态持久化到后端 store；连接只是视图，不是运行本身。

### ID 与上下文模型

- `thread_id`：对话线程，用户可见历史。`thread_id` ⊥ per-run `context`。
- `run_id`：一次 invocation；可包含多个步骤/工具调用。
- `message_id`：一次生成单元；前端 streaming 的最小订阅粒度。
- `context`：租户、用户、角色、feature flag、短期凭证等；每次 `POST /runs` 重新传入，thread 历史不直接包含它。

### 具体 stream / cancel / resume 合约

```text
1. 客户端打开  control  订阅（session/app 生命周期）。
2. 用户发消息 -> POST /runs
   { thread_id, context: {tenant_id, user_id, flags, ...},
     payload: {user_message, attachments} }
   <- 201 Created { run_id, message_id, status: "queued|running" }
3. 客户端用 message_id 打开 generation SSE：
   GET /streams/{message_id}?after={cursor}  SSE
   - 首帧：event:snapshot { seq, full_draft, run_state }
   - 增量：event:delta   { seq, delta }
   - 进度：event:tool_progress { seq, tool_name, status }
   - 终止：event:terminal { seq, status: completed|failed|cancelled,
                         final_snapshot, receipt }
4. 需要 HITL 时，control 通道下发：
   { type: "hitl_request", run_id, risk_tier, tool, args_preview, timeout_ms }
   客户端返回：
   { type: "hitl_response", run_id, decision: approve|deny, auth_token }
5. 取消：
   客户端发送：{ type: "cancel_run", run_id }
   服务端确认：{ type: "cancel_ack", run_id, status: "cancelling" }
   关闭 SSE、关闭 tab、路由跳转  ≠  cancel。
6. 断线重连：
   - Control：重新订阅，用 last_event_id / revision 折叠错过的生命周期。
   - Generation：SSE 用 Last-Event-ID 或 ?after=cursor；cursor 失效时返回 snapshot，不静默跳过。
```

### HITL 在运行中的位置（`cn-agent-permissions-sandbox` + `cn-agent-orchestration`）

- 工具按风险分级：读订单=auto；退款/发优惠券/外部发邮件=HITL；shell/代码执行=默认拒绝。
- Orchestrator 在调用高风险工具前 pause，抛出 `hitl_request`；控制通道转发；收到 approve 后 resume。
- 超时未批 = fail，返回 receipt 说明用户未批准。

### Decision Table

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| **dual-stream：Control 用 WS，Generation 用 SSE/HTTP2** | token 洪水不会阻塞 cancel/HITL；多 tab 可独立订阅 generation | 浏览器要维护两个长连接；代理/防火墙对 WS 限制更多 | 浏览器或网络只允许单一通道时，改用逻辑双通道但保留优先级/反压 |
| **`thread_id` ⊥ per-run `context`** | 多租户隔离；同一对话可切换租户/用户/flag 而不污染历史 | 每次运行都要显式传递 context；context 过大时需压缩或引用 | 上下文体积或租户维度继续膨胀 |
| **运行状态持久化到后端，连接仅作视图** | 崩溃恢复、多 tab、dispose≠cancel | 存储/IO 成本；首次 token 延迟略增 | 运行极短且可接受丢数据 |
| **HITL 通过 control 通道同步等待 + 超时失败** | 用户有明确的 approve/deny 入口；超时自动拒绝 | 用户离开页面会导致运行挂起/失败 | 改为 async webhook resume（如邮件审批） |
| **取消必须显式 `cancel_run`；关闭 tab = dispose viewer** | 支持多标签、后台继续、避免误杀 | 可能产生孤儿运行，需要成本监控 | 孤儿运行成本不可接受时，引入空闲/ budgets 自动终止 |
| **每 stream 使用短期 token/scope 鉴权** | 降低 URL/token 泄露风险；可按 run 撤销 | 需要 token 刷新/网关逻辑 | 鉴权基础设施不支持时 |

### Weakest point

**团队坚持的“一个 WebSocket 搞定一切”**：在 token 洪峰或慢客户端场景下，control 帧会被生成帧淹没，cancel/HITL 延迟从毫秒级掉到秒级甚至分钟级，用户会觉得“取消按钮坏了”。这是最先暴露的生产事故形态。

### Skills composed

本轮实际调用的技能块：

- `cn-agent-design`：驱动整体构图与决策表。
- `cn-agent-run-lifecycle`：定义 thread/run/message id、双通道、resume/cancel 合约、租赁与持久化。
- `cn-agent-permissions-sandbox`：HITL 风险分级、approve/deny 控制点。
- `cn-agent-orchestration`：在 loop 中 pause/resume HITL、硬预算、step caps。
- `cn-agent-runtime-cost`：token/$/wall-time 硬预算；防止流式运行失控。
- `cn-agent-observability-evals`：trace run 生命周期、stream 延迟、cancel 成功率。

---

## Turn 2：Worker 崩溃 mid-run；用户打开三个 tab；关闭一个 tab 当前会 kill job。什么会先崩？

### 先崩的东西（按时间顺序与影响面）

1. **最先被用户感知：关闭一个 tab 把整个运行杀掉。**
   因为当前实现把“最后一个 generation viewer 断开”等同于“取消运行”。用户开三个 tab 看同一次客服回复，关掉一个 tab，其他两个 tab 的运行立刻停止/报错。这是 `cn-agent-run-lifecycle` 明确禁止的 `dispose viewer == cancel` 反模式。

2. **紧接着在基础设施层暴露：worker 崩溃后运行直接消失。**
   运行状态只保存在 worker 内存/WebSocket session 里，没有 durable checkpoint。用户刷新页面后无法 resume，只能从头再来。

3. **重试时没有 lease fencing，可能导致双发。**
   客户端或调度器发现运行“失联”后重新派发，另一个 worker 接管；原 worker 可能只是网络分区并未真正死亡，于是两边同时执行同一 run，对 CRM/邮件/退款等产生重复副作用。

4. **单 WebSocket 全复用进一步放大控制面失效。**
   三个 tab 共享同一类连接模型时，控制消息（如 `hitl_request`）只发给某个特定 tab/连接；tab 关闭后 HITL 状态悬空，运行永远挂起。

### 修复方案

- **dispose viewer ≠ cancel**：运行生命周期与观众（viewer）订阅解耦。SSE 关闭只释放客户端缓冲区；运行继续直到完成/失败/显式 cancel/预算耗尽。
- **Durable checkpoint + run lease**：每个 worker 持有一个带 fencing token 的租约；写 checkpoint 与提交副作用时必须校验 token；过期租约只能被新一代 token 覆盖。
- **Idempotent start**：`POST /runs` 支持幂等键 `client_run_key`；重复请求返回同一 run_id，避免崩溃重试双发。
- **多 tab 友好**：每个 tab 用相同 `message_id` 独立订阅 generation SSE；终端事件按 `event_id` 去重；control 通道按 session 或用户维度广播生命周期。
- **Webhook fallback**：长运行或 HITL 超时时，运行可通过 webhook 异步完成，不必强绑浏览器在线。

### Decision Table

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| **运行状态持久化到 backend store，不在 worker 内存或 socket 中** | worker 崩溃可恢复；多 tab 不依赖同一连接 | checkpoint 写入延迟与存储成本 | 所有运行都是秒级短任务且可丢 |
| **每个 worker 持有带 fencing token 的 run lease** | 防止崩溃重试导致双发 | lease 管理、时钟漂移、过期窗口调参 | 运行无副作用或纯只读 |
| **dispose viewer ≠ cancel；cancel 必须显式 control 事件** | 多 tab、后台运行、误关闭 tab 不丢结果 | 可能产生孤儿运行 | 孤儿成本不可控时加 budgets/空闲回收 |
| **Idempotent start（client_run_key / run_id 幂等）** | 网络超时/崩溃后的重试不会双发 | 需要存储端唯一约束 | 运行完全不可重试 |
| **多 tab 独立订阅 generation + 终端事件去重** | 一个 tab 断开不影响其他 tab | 客户端需要事件去重逻辑 | 产品只允许单 tab |
| **长运行/HITL 超时后转 webhook 完成** | 用户不在线也能拿到结果 | 需要 webhook 重试与幂等 | 所有任务都同步等待 |

### Weakest point

**lease fencing 没调好之前，worker 崩溃后的第一次恢复就会双发**：如果 lease TTL 太短，网络抖动导致误判；如果 TTL 太长，恢复时间又太慢。最脆弱的临界点就是“原 worker 其实还活着，只是被调度器认为死了”。

### Skills composed

- `cn-agent-run-lifecycle`：dispose≠cancel、checkpoint、resume cursor、lease、fencing token。
- `cn-agent-orchestration`：HITL pause/resume、abort 条件、step/time/$ caps。
- `cn-agent-permissions-sandbox`：HITL 超时与批准收据、副作用工具的批准边界。
- `cn-agent-observability-evals`：孤儿运行、双发、resume 成功率、cancel 延迟监控。
- `cn-agent-runtime-cost`：重复运行成本、孤儿运行预算上限。

---

## Turn 3：加入 shell 诊断沙箱、短期 CRM 凭证、cron 定时 digest

### 新增需求澄清

- **Shell 诊断**：客服智能体有时需要跑 `kubectl logs`、`curl` 内部健康检查端点、解析日志。属于 execute 类工具，必须隔离。
- **短期 CRM 凭证**：智能体需要调用 CRM API 查询/修改客户记录。不能给模型长期 API key；要用 scoped、短命、可撤销的 token。
- **Cron 定时 digest**：每天/每周给租户管理员生成客服摘要报告。无人在线等待，适合异步 webhook 触发与完成。

### 设计决策

1. **Shell 诊断沙箱**
   - 用容器/VM/OS sandbox 执行；每次运行 fresh 或 assistant-scoped + TTL。
   - 网络 egress 默认拒绝；需要访问的内部端点走 allowlist。
   - 命令用 argv 数组而非 shell 字符串；路径 canonicalize；拒绝 `..`。
   - 命令分三级：只读诊断可 auto-run；带网络/写操作的需 HITL；`curl ... | bash`、`rm -rf /`、`sudo` 等模式默认拒绝。
   - Wall-time 上限：普通命令 30s，日志抓取 5min；可 cancel。

2. **短期 CRM 凭证**
   - 凭证由 host-side credential broker 在工具执行前临时换取。
   - 模型只拿到引用（`credential_ref`），看不到 raw key。
   - token 按 `tenant_id + user_id + tool_name` 限定 scope；TTL 短（如 5min）。
   - 注入方式：环境变量或 sandbox 挂载，不进 prompt，不进 trace（除非脱敏）。

3. **Cron 定时 digest**
   - 调度器 `POST /runs` 触发，payload 带 `trigger: "cron"`、目标租户、webhook_url。
   - 运行完全异步：用户无需开浏览器；dispose viewer 问题自然不存在。
   - 仍然需要 checkpoint + lease：cron 任务可能长、可能崩溃，必须 resume 且不能双发。
   - 完成后向 webhook 推送摘要或失败 receipt。
   - 设置运行预算（max tokens/$/time），防止 digest 变成资源黑洞。

### 更新后的 stream / cancel / resume / cron 合约

```text
# Shell 诊断工具 schema
{
  "tool": "shell",
  "args": {
    "argv": ["kubectl", "logs", "deploy/support", "--tail=100"],
    "timeout_ms": 300000,
    "sandbox_profile": "diagnostics-readonly",
    "credential_refs": [{"name": "k8s_ro", "scope": "logs:read"}],
    "network_allowlist": ["k8s-api.internal:443"]
  }
}

# Cron 触发运行
POST /runs
{
  thread_id: null,           # cron 不绑定用户对话线程
  context: { tenant_id, trigger: "cron", job_name: "daily_digest" },
  payload: { ... },
  async: {
    webhook_url: "https://tenant.example.com/digest",
    deadline_ms: 600000
  }
}
<- { run_id, message_id, status: "queued" }

# 运行中 cancel 仍然显式
{ type: "cancel_run", run_id }

# Resume / lease 合约
- 每个 checkpoint 写入包含 fencing_token。
- worker 心跳保活 lease；lease 过期后其他 worker 只能以更高 generation token 接管。
- stale worker 的写操作/副作用提交因 token 不匹配被拒绝。
```

### Decision Table

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| **Shell 诊断在 fresh sandbox / 受限 network 中执行** | 防止 prompt 注入、路径逃逸、横向移动 | sandbox 启动时间、资源开销 | 所有诊断命令都是纯只读且完全可信 |
| **CRM 凭证走 broker + 短命 scoped token，不进入 prompt** | 降低 key 泄露、模型日志泄露、越权调用 | 需要 credential broker 与 CRM 签发能力 | CRM 不支持 scoped token 时退到 HITL + vault 注入 |
| **Shell 命令按风险分级：只读诊断 auto / 写/网络 HITL / 高危模式拒绝** | 保留自动诊断效率，锁住爆炸半径 | 权限模型复杂；首次 HITL 打断流 | 用户建立明确命令模式后升级到 pattern-based auto-approve |
| **Cron digest 作为 async webhook-invoked run，带 checkpoint + lease** | 无需浏览器在线；崩溃可恢复；不会双发 | 需要持久队列/webhook 重试/幂等 | digest 需要用户实时互动 |
| **Cron 运行也设 hard budget（token/$/time）** | 防止定时任务变成资源黑洞 | 复杂 digest 被截断 | 数据量增长后拆分 chunk 或升预算 |
| **Store/Checkpoint 按 tenant/user 命名空间隔离** | 多租户隔离；防止 cross-tenant leak | 存储管理、跨 workspace 共享变复杂 | 出现明确的跨租户共享需求 |

### Weakest point

**沙箱与凭证 broker 的运维复杂度**：生产里第一次事故往往不是模型出错，而是沙箱挂载范围过大、egress 规则漏配，或 credential broker 挂掉导致所有 CRM 调用失败。这两处配置错误会直接击穿“短期凭证+沙箱”的安全边界。

### Skills composed

- `cn-agent-permissions-sandbox`：shell 风险分级、HITL、allowlist、argument policy、sandbox 隔离、credential brokering。
- `cn-agent-run-lifecycle`：cron 异步运行、webhook 完成、checkpoint/lease/resume 在定时任务中的延续。
- `cn-agent-tool-protocol`：shell schema（argv、timeout、sandbox_profile、credential_refs）、CRM 工具 schema、receipt 字段。
- `cn-agent-orchestration`：在 loop 中暂停等待 HITL、超时 abort、budget cap。
- `cn-agent-runtime-cost`：cron digest 的预算上限、token/$/time 硬截断。
- `cn-agent-observability-evals`：审计 shell 调用、凭证使用、孤儿 cron、双发、eval suite。

---

## 评估断言覆盖检查

| 断言 | 覆盖位置 |
|------|----------|
| Dual-stream：control ≠ generation | Turn 1：Control 用 WS，Generation 用 SSE/HTTP2；Turn 2 再次强调多 tab 独立订阅 generation |
| `thread_id` ⊥ `context` | Turn 1：thread_id 表示对话，context 承载租户/用户/flag，每次运行独立传入 |
| dispose viewer ≠ cancel | Turn 1 显式定义；Turn 2 作为“最先崩”的问题根源 |
| lease + fencing token | Turn 2 修复方案；Turn 3 cron 合约中再次写入 checkpoint 含 fencing_token |
| checkpoint / resume | Turn 1 durable state；Turn 2 崩溃恢复；Turn 3 cron 任务也 checkpoint |
| 多 tab | Turn 1 独立 generation 订阅；Turn 2 终端事件去重 |
| 具体 stream/cancel/resume 合约 | Turn 1 给出完整 POST /runs、SSE、WS、HITL、cron 扩展的合约 |
| Shell 沙箱 | Turn 3：fresh sandbox、network allowlist、argv、path canonicalization、timeout |
| 短期 CRM 凭证 | Turn 3：credential broker + scoped short-lived token，不进入 prompt |
| Cron 定时 digest | Turn 3：async webhook-invoked run、checkpoint/lease、budget |
