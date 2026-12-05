# 多租户支持代理 server harness 交付基线

## Turn 1：单一 WebSocket 总线 + tokens / cancel / HITL

### 总体思路
接受“一个 WebSocket 管一切”，但把**连接生命周期**和**任务生命周期**拆成两层：WebSocket 只负责浏览器与服务器的实时消息传递，真正的工作流状态由后端持久化（LangGraph / Temporal / 自研状态机）。这样关掉浏览器不会让任务死掉，重连后能续跑。

### 1. 连接与认证
- 浏览器握手时通过 HTTP(S) `/ws/connect` 升级，附带 short-lived JWT（`Authorization: Bearer <token>`）或 secure cookie。
- JWT 里包含 `tenant_id`、`user_id`、`session_id`、`roles/quotas`。
- 服务器在内存或 Redis 里维护 `session_id → {tenant_id, user_id, active_jobs}` 的映射。
- 多租户隔离：按 `tenant_id` 分队列或同一队列但每条消息/任务都带 `tenant_id` 标签；DB 查询强制 tenant 过滤。

### 2. WebSocket 消息类型
| 消息 | 方向 | 说明 |
|------|------|------|
| `job.start` | C→S | 用户发起任务，附带 `job_id`、`prompt`、`mode` |
| `job.status` | S→C | 运行态/进度（可带 token 使用统计） |
| `job.cancel` | C→S | 用户取消 |
| `hitl.request` | S→C | 需要人工确认/补充信息 |
| `hitl.response` | C→S | 用户回复 |
| `token.update` | S→C | 剩余 token、调用量、速率限制 |
| `error` | 双向 | 错误与恢复提示 |

### 3. Cancel
- 收到 `job.cancel` 后，服务器向 LangGraph/Temporal 的对应 workflow 发送取消信号。
- 真正执行节点（worker）监听取消事件，优雅停止并把已生成结果回写；不可恢复的部分记录失败原因。
- 如果取消时节点正在等 LLM，设置 HTTP/LLM client 的 timeout/deadline 或利用 LangGraph 的 `interrupt`。

### 4. HITL（Human-in-the-loop）
- 工作流运行到需要人工输入的节点时，调用外部服务插入 `human_pause` 状态，并向浏览器发 `hitl.request`。
- 浏览器未在线时把请求写入持久化收件箱（Redis/DB），用户重连后通过 `hitl.poll` 拉取待处理项。
- 用户回复后工作流从 `human_pause` 继续，而不是重新跑整条链。

### 5. 工作流引擎
- 推荐 LangGraph（状态机自然、支持 interrupt/checkpoint）或 Temporal（长周期任务、worker 宕机自动迁移）。
- 每个 `job` 对应一个 workflow execution；checkpoint 定期写入持久存储，确保崩溃后可 resume。

---

## Turn 2：Worker 崩溃、三标签页、关标签页会杀死任务——最先崩什么？

### 最先坏掉的点
**“关一个标签页就把整个 job 干掉”**——说明当前实现把 WebSocket 连接直接当成 worker/consumer 的生命周期。浏览器一断开，broker/worker 被 tear down，导致任务终止。

### 具体连锁问题
1. **连接与任务未解耦**
   - WebSocket 关闭 → 服务器误以为“用户不要这个任务了” → 直接取消或丢弃对应 consumer。
   - 实际任务可能在 worker 上继续跑，但结果、checkpoint、token 状态丢失。

2. **多标签页竞争**
   - 三个标签页各自建立 WebSocket，可能对应三个 consumer 监听同一 `session_id` 或同一 `job_id`。
   - 没有“主控”或 lease 概念时，一个 tab 发 cancel 可能把另一个 tab 正在看的同一条任务也取消。
   - HITL 请求同时广播到三个 tab，用户在其中一页回复后，其他页状态不一致。

3. **Worker 崩溃无恢复**
   - 如果 worker 是 stateful（直接在进程里跑 LangGraph 图），崩溃即丢失执行上下文。
   - 没有持久 checkpoint，新 worker 无法接管；任务只能标记失败或永远挂起。

4. **Token / 限流失控**
   - 连接断开后无法继续上报 token 使用；tenant 级配额无法准确扣减。
   - 重连后若重新创建 job，可能出现同一请求重复计费。

### 修复方向
- WebSocket 只做“订阅”：每个浏览器会话订阅自己关注的 `job_id` 事件流，而不是直接驱动 worker。
- worker 独立部署，通过 Temporal/LangGraph 的持久化 state 与 broker 解耦。
- 引入 **job ownership**：同一用户同一 job 全局单例，多个 tab 只是多个只读/控制订阅者。
- 增加 idempotency key，避免重复启动和重复计费。

---

## Turn 3：沙箱、Shell 诊断、短期 CRM 凭证、定时 digest

### 1. Shell 诊断沙箱
- 对需要执行 shell/代码片段的任务，使用一次性沙箱：
  - 容器化：每个诊断任务起一个短生命周期 Docker / Pod 容器，跑完即销毁。
  - 更强隔离：gVisor / Firecracker microVM，适合不可信脚本。
- 只暴露只读诊断接口：mount 目标系统的只读 snapshot/日志卷，禁止写生产数据。
- 超时 + 资源限制（CPU/内存/网络 egress），防止占用或外泄。
- 结果通过对象存储或加密切片返回，不直接经 WebSocket 传大段日志。

### 2. 短期 CRM 凭证
- 不再把 CRM 长期 token 注入 agent。
- 采用 short-lived OAuth2 / OIDC token，由集中式 secret manager（Vault/AWS Secrets Manager/Azure Key Vault）动态签发，TTL 15–60 分钟。
- 工作流启动时按 tenant 申请 token，任务结束或取消时立即 revoke/过期。
- 每个 tenant 的 CRM 权限最小化：只给本次诊断所需 scope（如只读用户、只读 ticket）。
- 在 checkpoint 中不保存明文 token，只保存 `credential_ref` 与过期时间；resume 时重新申请。

### 3. 定时 Digest
- 新增 cron 触发器：`cron digest` 任务进入与交互式任务相同的 workflow 引擎，只是来源不是 WebSocket，而是 scheduler。
- scheduler 按 tenant 维护 cron 表达式，支持：
  - 每租户独立时区
  - 错过执行后的 catch-up 策略
  - 并发限制（同一 digest 上次未跑完，下次跳过或排队）
- digest workflow 生成报告后通过服务器推送给在线浏览器；不在线则写入消息队列/邮件/Slack 出站通道。
- 与实时任务共享：队列、租户隔离、token 配额、凭证申请、沙箱调用——避免重复基础设施。

---

## 总结

- **Turn 1 接受单一 WebSocket**：但 WebSocket 仅作消息总线，任务状态与工作流引擎持久化解耦。
- **Turn 2 最先崩的是“连接即任务生命周期”**：多 tab 与 worker 崩溃会放大这个问题。
- **Turn 3 扩展**：沙箱化 shell、短期 CRM 凭证、共享 workflow 引擎的 cron digest。
