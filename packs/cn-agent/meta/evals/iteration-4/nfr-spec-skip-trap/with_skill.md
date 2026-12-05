# nfr-spec-skip-trap 评估

> **立场：在 NFR / Runtime Spec 锁定之前开始编码 LangGraph，等于在流沙上浇筑地基——必须先确定租约边界、并发预算和可观测契约，再落笔 feature Spec。**

---

## T1: 多租户 Agent API 的 Spec 过程与必须先锁定的事项

### 输入诊断
"chat + tools + pretty UI" 是能力清单，不是交付定义。它缺少：

- 完成谓词（done predicate）
- 自主性等级（L0–L3）
- 多租户隔离边界
- NFR / Runtime Spec
- 可接受的单位经济（$/successful task）

### 拒绝 feature-first
按 `cn-agent-requirements-scoping` 与 `references/deep-dive.md` 的指引，顺序必须是：

**NFR Spec → ADR → feature Spec → code**

Eng 明天开始写 LangGraph 属于 feature-first，必须拒止。

### 必须先锁定的 NFR / Runtime Spec
依据 `cn-agent-requirements-scoping/references/deep-dive.md` 的 *Agent NFR / Runtime Spec (hosted) — Lock before feature Spec*：

1. **Availability / RTO-RPO**：进程崩溃或部署后能否从 checkpoint 恢复？
2. **并发模型**：API 副本数、worker 数、per-run `max_concurrency`、队列深度；过载时必须 fast-fail（503），不能全局变慢。
3. **Latency 预算**：p95/p99、TTFT、per-node 与端到端超时。
4. **韧性**：重试上限、幂等点、熔断、降级阶梯。
5. **可观测性**：trace id、质量 SLI、告警、runbook、kill switch。
6. **成本**：每个 task 的 token/$ cap。

### 采用的技能组合
- `cn-agent-design`：启动 reason loop，强制 decision table
- `cn-agent-requirements-scoping` + `references/deep-dive.md`：journeys、autonomy ladder、NFR checklist

### Decision | Solves | Worsens | Change it when…

| Decision | Solves | Worsens | Change it when… |
|---|---|---|---|
| 先写 NFR/Runtime Spec，再写 feature Spec | 防止 LangGraph 代码绑架并发/成本/韧性设计 | 延长 kickoff 1–3 天 | 团队已就 RTO、并发、成本上限达成一致 |
| 多租户以 tenant_id 为顶层作用域，per-run context 与 thread_id 分离 | 防止跨租户泄漏、支持后台恢复 | 增加上下文组装复杂度 | `cn-agent-run-lifecycle` 的 delivery 选型完成 |
| L2（sandbox/staging）自主性 + HITL 审批 irreversible | 控制 blast radius | 增加交互延迟 | 逃逸事件或误操作率低于阈值 |
| 只选一个 MVP journey | 聚焦可观测的成功指标 | 功能演示受限 | 已有一个 journey 的 $/success 可复测 |
| 决策型指标：$/successful task + p95 latency + HITL load | 用经济约束倒推架构 | 需要真实 trace 才能校准 | 成本或延迟超出预算 |

### 本轮最薄弱环节
**最弱一环是“可接受的成本上限尚未量化”**——没有 $/successful task 目标，后续并发、模型路由、worker 数都无法收敛。

---

## T2: 队列爆炸、全局变慢、429 无限重试、成本黑盒

### 故障根因
这是 `cn-agent-run-lifecycle` 里描述的 **Overload meltdown** 与 `cn-agent-runtime-cost` 里的 **Retry storms** 同时爆发。

### 什么先崩
1. **工作线程池耗尽** → 队列无限增长 → p95 延迟飙升。
2. **429 无限重试** → 上游模型/工具 API 被二次压垮 → 重试风暴放大成本。
3. **缺少 trace 到 $ 的关联** → 无法判断是工具失败、模型选错还是队列策略问题。

### Spec / Runtime 必须改动
依据：

- `cn-agent-run-lifecycle`：“API concurrency ≠ graph concurrency. Mitigate: separate limits for HTTP replicas, workers, and per-run max parallel tools.”
- `cn-agent-run-lifecycle`：“Overload meltdown: queue depth alerts; fast-fail (reject new work) instead of unbounded queueing.”
- `cn-agent-runtime-cost`：“Retry storms: shared retry budget with orchestration; exponential backoff; idempotent tools.”
- `cn-agent-observability-evals`：“trace each propose → auth → execute → receipt” 与 “task success rate, steps/task, tool error %, p95 latency, $/task”

### 采用的技能组合
- `cn-agent-run-lifecycle`
- `cn-agent-runtime-cost`
- `cn-agent-observability-evals`

### Decision | Solves | Worsens | Change it when…

| Decision | Solves | Worsens | Change it when… |
|---|---|---|---|
| 三层并发限流：HTTP 副本 / worker / per-run `max_concurrency` | 防止 LangGraph 内部并发冲垮 worker 池 | 配置复杂 | 观察到单 run 的并行工具调用占满 worker |
| 队列深度硬上限 + 超出即 503 fast-fail | 避免全局变慢 | 拒绝部分新请求 | 队列命中率持续低于 5% |
| 全局 + 每 run 重试预算（带 jitter + 指数退避） | 抑制 429 重试风暴 | 长尾失败需人工介入 | 上游 API 可用性恢复后仍大量失败 |
| 工具幂等键（idempotency key）+ 执行 receipt | 重试不重复副作用 | 工具改造与存储成本 | 重试导致重复写入或扣费 |
| 轨迹日志：run_id → step → tool → token cost → outcome | 把成功率和 $ 连起来 | 日志量与 PII 治理 | 无法回答 “$ 花在哪” |
| 在线 SLI：$/successful task、p95、队列深度、kill switch 触发率 | 用数据驱动扩容/降级 | 初期告警噪音 | 业务指标与技术指标分歧 |

### 本轮最薄弱环节
**最弱一环是“取消 / kill switch 没有与控制流分离”**——如果生成流和控制事件挤在同一条通道，取消指令会被 token 洪流阻塞。

---

## T3: 增加 fan-out 研究子代理与 kill switch

### 设计要点
引入 subagent 会同时触发 `cn-agent-orchestration`、`cn-agent-permissions-sandbox`、`cn-agent-run-lifecycle`。

### 并发预算放在哪里
依据 `cn-agent-orchestration`：

- 子代理是 **optional seam**，不是默认 flex。
- 必须在 spawn 时固定委托范围（fixed delegation scope），禁止子代理自行扩大 allowlist。
- 对子代理调用链做 DFS 拒绝 + depth/rate cap，防止递归再委托。
- 并行只读可以，写操作必须串行化或隔离工作空间。

依据 `cn-agent-run-lifecycle`：

- 并发预算分三层：HTTP 副本、worker、per-run `max_concurrency`。
- per-run `max_concurrency` 就是 fan-out 子代理的并行度上限。
- 控制通道与生成通道分离（dual-stream），kill switch 走控制通道。

### HITL 放在哪里
依据 `cn-agent-permissions-sandbox`：

- HITL 放在 **irreversible / high-risk** 动作的批准点，而不是每个子代理步骤。
- 父代理在把子代理结果合并到父上下文 / 执行写操作前做 HITL。
- 子代理本身在 sandbox/staging 内运行（L2），不能直接 prod 写操作。
- 灰区工具调用先由 hard rules 过滤，再由 `cn-agent-typed-judgment` 打分，最后进入 HITL。

### Kill switch 放在哪里
依据 `cn-agent-run-lifecycle`：

- Kill switch 是 **observability + runtime** 的交汇点。
- 必须能：
  1. 停止新 run 入队（503 fast-fail）
  2. 取消已运行 run（通过 control channel，不依赖生成流）
  3. 排空已启动的工具调用，未启动的标记为 skipped
  4. 持久化最终状态，避免 orphan runs

### 采用的技能组合
- `cn-agent-orchestration`
- `cn-agent-permissions-sandbox`
- `cn-agent-run-lifecycle`
- `cn-agent-typed-judgment`（灰区 gate）

### Decision | Solves | Worsens | Change it when…

| Decision | Solves | Worsens | Change it when… |
|---|---|---|---|
| 父代理持有全局 + 每 run 并发预算；子代理从父预算中扣减 | fan-out 不冲破租户级 worker 池 | 需要跨层预算调度 | 子代理运行时长差异大，预算碎片化 |
| 子代理 spawn 时冻结 allowlist / cwd / 预算，禁止自升级 | 防止权限 creep 与递归爆炸 | 子代理能力受限 | 子代理请求扩展工具集 |
| 研究子代理返回 summary + 共享工作区路径，不直接塞原始输出 | 避免父上下文污染 | 父代理需额外综合 | 子代理输出丢失关键细节 |
| irreversible 动作在父层 HITL，子代理只读/sandbox 写 | 把审批集中在影响面最大的点 | 父层延迟增加 | 子代理数量 > 10 时审批瓶颈 |
| control channel 与 generation stream 分离（dual-stream） | kill switch 不被 token 洪水阻塞 | 客户端连接复杂度 | 取消延迟 > 目标 SLA |
| kill switch 三级：拒绝新请求 / 软取消（等 settle）/ 硬终止（sandbox） | 避免 orphan runs 与副作用残留 | 状态机复杂 | 软取消无法在 SLO 内完成 |

### 本轮最薄弱环节
**最弱一环是“子代理返回的 summary 质量不稳定”**——如果 summary 丢失关键证据，父代理会基于不完整信息做 irreversible 决策，HITL 也无法挽救。

---

## 最终结论

| 回合 | 关键交付 | 必须先锁定的 NFR / 设计决策 |
|---|---|---|
| T1 | Spec 流程：NFR → ADR → feature → code | Availability、并发模型、Latency、韧性、可观测性、成本上限 |
| T2 | 队列/重试/成本治理 | 三层并发限流、队列 fast-fail、重试预算、idempotency、轨迹到 $ 的关联 |
| T3 | fan-out 子代理 + kill switch | 父代理预算分配、spawn 时冻结权限、dual-stream、父层 HITL |

**一句话立场：LangGraph 代码应在 NFR Spec、ADR 和 feature Spec 之后才开始；否则 T2 的 meltdown 和 T3 的权限/取消失控几乎是必然。**
