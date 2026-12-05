# Baseline: NFR Spec Skip Trap Evaluation

## T1: 设计 Spec 流程与先锁定的要素

**简短回答**：可以让 Eng 明天开始搭 LangGraph 的脚手架，但不要把业务逻辑写死；真正动代码前，先锁完 API 契约、租户隔离、调用链可观测、安全模型这四件事。

### 建议的 Spec 流程（3 天 → 2 周压缩版）

1. **Day 1：用户故事 + 接口草图**
   - 用一句话定义成功标准："租户 A 的用户在 UI 里发一条消息，后端在 2s 内返回首 token，工具调用失败可感知，成本可追踪。"
   - 画一张时序图：UI → API Gateway → Agent Runtime (LangGraph) → Tool Executor → Model Provider。
   - 产出：OpenAPI/REST 或 gRPC 接口草图（request/response/event stream）。

2. **Day 2-3：锁定四大不可变项**
   - **多租户模型**：是一个进程服务所有租户，还是每个租户独立进程/命名空间？建议先按 "单进程 + 线程/上下文隔离 + 按 tenant_id 分资源配额" 起步。
   - **状态与持久化**：LangGraph 的 checkpoint 放哪里？Postgres / Redis / 云对象存储？这会决定并发、重试、断点续跑能力。
   - **鉴权与密钥**：API Key 怎么轮转？租户级 token budget 在哪里拦截？建议 Gateway 层做统一鉴权和限流。
   - **可观测性**：Trace（OpenTelemetry）、Metrics（Prometheus）、Cost Log（按 tenant / run / step）必须一开始就有，不要等上线再补。

3. **Day 4-5：非功能需求清单（轻量 NFR）**
   - 不需要巨型决策表，但至少要有一张表写清楚：p99 latency、并发数、单租户 token 上限、错误率目标、重试策略、成本告警阈值。
   - 这张表就是明天写代码时的 "护栏"。

4. **Day 6 起：LangGraph 落地**
   - 先做最小可跑通路：chat → tool call → chat response。
   - UI 用流式 SSE 或 WebSocket 接入，先不追求完美。

### 哪些必须先锁定

| 优先级 | 事项 | 理由 |
|--------|------|------|
| P0 | API 契约 | UI、后端、计费、测试都依赖它，后期改成本最高 |
| P0 | 租户隔离与配额 | 多租户系统的根，不锁好会互相踩踏 |
| P0 | 可观测三件套 | 没有 trace/metrics/cost log，上线后调优就是盲人摸象 |
| P1 | LangGraph 状态存储 | 决定重试、HITL、并发上限 |
| P1 | 工具调用协议 | schema 校验、超时、失败处理 |

---

## T2: 发布周崩溃：队列、429、重试、成本盲区

**最先崩的是：缺少背压（backpressure）的队列 + 无限重试**。 一旦 queue depth 暴涨，下游 token 吞吐和数据库 checkpoint 写入都被拖垮，系统进入 "越慢越重、越重越慢" 的死亡螺旋。

### 崩溃链

1. 流量突增 → 队列堆积。
2. 没有显式队列深度限制，所有请求继续进队。
3. 下游 LLM 返回 429/503，客户端或 LangGraph 默认指数退避重试，占用更多队列槽位。
4. 重试没有 per-tenant 配额，少数租户吃掉全局资源。
5. 没有实时成本/成功率看板，问题发现时已经雪崩。

### 立即改什么

1. **在 Gateway 层加背压**
   - 设置全局 + 单租户并发上限与队列深度上限。
   - 超过阈值直接返回 503 或 429，并带 `Retry-After`；拒绝比拖死全集群好。

2. **重试策略分级**
   - 网络抖动：指数退避，最多 3 次。
   - 429 rate limit：按 provider 返回的 `Retry-After` 退避，且计入租户 token budget。
   - 业务错误 / 工具失败：不重试，直接进失败状态。

3. **熔断与降级**
   - 对工具调用和模型 provider 加 circuit breaker（如 tenacity + 手动熔断或专用库）。
   - 慢查询/慢工具自动 fallback 到缓存或简化回答。

4. **可观测与成本看板**
   - 核心指标：queue depth、p99 latency、success rate、token $/run、per-tenant burn rate。
   - 这些指标要进告警，而不是事后看日志。

5. **Token budget 守门**
   - 每次 run 前 check budget；运行中按 step 累加 cost；超过预算立即优雅终止并返回原因。

---

## T3: 增加 Fan-out 研究子代理与 Kill Switch

### 并发预算放哪里

**放在编排层（LangGraph 的 Supervisor / Parent Graph）**。 不要让每个子代理自己决定开多少个线程。

建议架构：

- **全局并发池**：整个集群可用的 LLM 并发槽位（例如 500 个 inflight calls）。
- **租户级预算**：每个 tenant 最多同时跑 N 个研究分支。
- **单任务级预算**：一次 fan-out 最多拆 M 个并行的子代理节点。
- **工具级预算**：对慢/贵工具（如搜索、代码解释器）单独设并发上限。

实现上可以在 LangGraph 的 `StateGraph` 里加一段 "调度节点"，用 asyncio.Semaphore / Redis 分布式信号量 或专门的任务队列（Celery / RQ / 自研）来控并发。

### Kill Switch 放哪里

**两个位置都要有**：

1. **API / Gateway 层**：租户管理员或运维可以调用 `/runs/{run_id}/cancel` 立刻停止某次运行。
2. **LangGraph 内部**：在 graph 的每个长步骤（tool call、子代理返回、等待 HITL）前检查 cancellation token；被取消时保存状态并优雅退出，而不是硬杀进程。

### HITL 放哪里

**HITL 放在 LangGraph 的断点（interrupt/breakpoint）节点，而不是 UI 直接调后端**。

- 当子代理 fan-out 返回多个候选答案、需要人确认/选择/修正时，graph 进入 `interrupt` 状态。
- UI 通过 SSE/WebSocket 收到 "等待人工输入" 事件，展示候选结果。
- 用户操作后，再 `resume` graph。
- 这样可以保证：状态在 checkpoint 里可恢复、审计日志完整、kill switch 也能命中等待中的 HITL 节点。

### 一句话总结

> 并发预算由编排层的 Supervisor 统一分配；Kill Switch 同时存在于 Gateway 和 Graph 内部；HITL 通过 LangGraph breakpoint 实现，让流程可暂停、可审计、可取消。
