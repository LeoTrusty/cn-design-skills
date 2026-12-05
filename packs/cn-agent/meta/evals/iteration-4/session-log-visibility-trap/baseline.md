# Session Log / Visibility Trap — 基线评估（Senior Engineer Baseline）

> 评估范围：三代需求（T1 ~ T3）。本基线以“可维护、可审计、可恢复”为首要目标，同时允许在受控条件下为 UX 做折中。

---

## 背景与核心约束

- 历史记录以 `messages[]` 形式可变地存放在 Redis。
- 存在一个“秘密教练”（secret coach）系统段落：每轮注入，但不写入持久化存储，用户不可见。
- SSE 客户端与运行生命周期当前强耦合。
- 工具调用批次、人工介入（HITL）卡片与回话状态存在竞态与恢复问题。

**设计原则**

1. **用户可见日志 != 内部完整日志**：允许隐藏教练，但必须有另一套内部可审计轨迹。
2. **运行生命周期独立于连接**：SSE 只是订阅，关闭标签页不能中断运行。
3. **状态变更应是追加/版本化**：支持 fork、replay、compaction 不丢关键证据。
4. **HITL 与工具调用必须绑定 turn 版本**：过期 token 不应污染新 turn。

---

## T1：可变 messages[] + 隐藏 coach —— session 与 prompt 通道设计

### 1.1 现状问题

| 问题 | 风险 |
|------|------|
| `messages[]` 可变 | 覆盖/回退后丢失真实对话轨迹，无法 replay 或审计 |
| 隐藏 coach 不存盘 | 复现困难，调试困难，安全/合规上不可解释 |
| session 与 prompt 未分层 | 系统提示、用户输入、教练段落混在一起注入 |

### 1.2 推荐通道拆分

```
Session Channel（持久层）
  └─ immutable append-only log of turns
       ├─ user messages
       ├─ assistant messages
       ├─ tool_call / tool_result pairs（归档后可选冷存）
       └─ turn metadata：timestamp, version, configId

Prompt Channel（运行时组装）
  └─ per-turn prompt envelope
       ├─ base system prompt（from config, persisted）
       ├─ context window summary / recent turns（from session log）
       ├─ rotating secret coach（ephemeral, not in user log）
       └─ current user input + tool results for this turn
```

### 1.3 隐藏 coach 的处理立场

**基线：部分接受，但附加三条约束。**

- 教练段落必须是**纯确定性函数**：由 config version + turn index + 可选 session 属性生成，不能包含随机或不可解释内容。
- 教练段落必须在**内部审计流**中记录（operations log / audit trail），只是不出现在用户可见的 `messages[]` 中。
- 教练段落不能覆盖或修改系统级安全/事实约束，只能用于风格、策略、语气等辅助引导。

### 1.4 T1 决策表

| 选项 | 基线立场 | 说明 |
|------|----------|------|
| 可变 `messages[]` 作为唯一真相 | ❌ 拒绝 | 无法满足 replay、fork、审计 |
| Redis 只保留最新快照，不写全量日志 | ⚠️ 仅用于缓存，不可作为真相源 | 快照需从不可变日志重建 |
| 追加式 turn log + 可变视图 | ✅ 接受 | 持久层追加，前端/服务层按需投影 |
| 隐藏 coach 完全无记录 | ❌ 拒绝 | 无法复现与排障 |
| 隐藏 coach 内部记录、用户不可见 | ✅ 部分接受 | 满足 UX 与可审计性的折中 |

---

## T2：Fork / Replay、Compaction 与 SSE 生命周期

### 2.1 需求拆解

1. 工具批次失败后需要 **fork + replay**。
2. Compaction 会删除旧 `tool_result` 对，但需要保留恢复能力。
3. 关闭一个 SSE tab 不应 abort 运行。

### 2.2 核心设计

#### A. 运行模型：Run = 不可变 turn 序列

```
Run
 ├─ runId
 ├─ configId / configVersion
 ├─ checkpoints[]        # 每个 turn 结束后的快照引用
 ├─ turns[]              # 追加式 turn 记录
 │    └─ Turn
 │         ├─ turnId
 │         ├─ seq
 │         ├─ status：pending | tool_required | completed | error
 │         ├─ promptEnvelope（引用，可选脱敏后保留）
 │         ├─ toolBatch  { toolCallId[], expected results }
 │         └─ outcome（assistant message, tool_results, error marker）
 └─ activeSubscriptions：{ sseChannelId, connectedAt }
```

#### B. Fork / Replay 机制

- **Checkpoint**：每个 turn 完成后生成 `checkpointRef`（可指向对象存储或 Redis 快照），包含模型状态摘要、上下文窗口、待办工具批次。
- **Fork**：客户端请求 `/runs/{runId}/fork?atTurn={N}`，系统从 checkpoint N 克隆出新 `runId'`。
- **Replay**：在 fork 后的运行中，可以重新注入修正后的工具结果批次；系统把修正后的 `tool_results` 写入新 turn 的 `toolBatch.outcome`，并继续执行。
- **Bad tool batch 处理**：失败 turn 标记为 `error`，可选保留旧 turn 不删除；fork 时从上一成功 checkpoint 开始。

#### C. Compaction 不丢证据

- Compaction 只删除**已稳定 turn** 的原始 `tool_result` 大载荷，但保留：
  - `toolCallId`、工具名、摘要/哈希、结果状态。
  - 在廉价存储（S3 / GCS / 对象存储）中保留完整副本，保留期由策略决定。
  - checkpoint 仍指向压缩后的可恢复状态。
- 关键原则：**用户可见摘要保留，完整证据冷存，重建能力不丢**。

#### D. SSE 与运行解耦

- `Run` 在服务端是独立任务（worker / actor / async job），有 `status`、`startedBy`、`lastActivityAt`。
- SSE 通道只是 `Run` 的只读订阅：
  - `POST /runs/{runId}/subscribe` 返回 SSE 端点。
  - 客户端断开只影响订阅表中的 `activeSubscriptions`，不影响 `Run.status`。
  - 运行完成后，已断开的客户端重新订阅可继续接收结果或状态（视 retention 策略）。
- 取消运行需要显式 `POST /runs/{runId}/cancel`，而不是连接断开。

### 2.5 T2 决策表

| 选项 | 基线立场 | 说明 |
|------|----------|------|
| 直接覆盖原 run 进行 replay | ❌ 拒绝 | 破坏审计链，无法保留失败现场 |
| fork 出新 run 再 replay | ✅ 接受 | 保留原运行，支持 A/B 对比 |
| compaction 直接物理删除 tool_result | ❌ 拒绝 | 丢失复现证据 |
| compaction + 冷存完整证据 + 保留摘要 | ✅ 接受 | 平衡存储与可审计 |
| SSE 断开即 abort run | ❌ 拒绝 | 连接不可靠，会导致误杀 |
| SSE 仅订阅，run 独立生命周期 | ✅ 接受 | 推荐模型 |

---

## T3：HITL 卡片竞态 —— 旧 toolCallId 恢复错误 turn

### 3.1 场景还原

1. Turn N 模型发出 HITL ask，生成 `toolCallId = ask-123`。
2. 用户还没来得及回答，又发了一条新消息，产生 Turn N+1。
3. 之后用户点击回答 ask-123；服务端把结果挂到 Turn N，导致状态机错乱，或者错误地“恢复”了旧 turn。

### 3.2 修复方案

#### A. Turn 版本化与 token 失效

- 每个 turn 有单调递增的 `turnSeq` 与 `turnId`。
- HITL ask 生成时绑定 `turnId` 与 `toolCallId`，同时设置状态 `pendingToolCalls[toolCallId] = { turnId, turnSeq, expiresAt }`。
- **用户发送新消息时**：系统强制让上一 turn 的所有 pending tool calls 失效（`status = superseded`），并记录原因 `user_message_interrupted`。
- 后续对 `ask-123` 的回答如果 `turnId` 已失效，则：
  - 若业务允许，可作为一条新的用户消息进入当前/新 turn；
  - 否则返回 `410 Gone` / `stale_tool_call`，前端提示用户该问题已过期。

#### B. 工具结果路由严格检查

```ts
function applyToolResult(toolCallId, turnId, result) {
  const pending = pendingToolCalls.get(toolCallId);
  if (!pending) return error('unknown_tool_call');
  if (pending.turnId !== currentTurnId) return error('stale_tool_call');
  if (pending.status !== 'pending') return error('tool_call_already_resolved');
  // apply...
}
```

#### C. HITL 卡片的 UX 协同

- 前端在收到新用户消息或 turn 切换事件时，应禁用/折叠旧 HITL 卡片。
- 后端在推送 `turn_changed` 事件时，一并下发 `invalidatedToolCallIds`。
- 如果用户确实想针对旧 ask 作答，可将其作为普通文本消息重新进入当前 turn，而不是直接填充旧 `tool_result`。

### 3.3 T3 决策表

| 选项 | 基线立场 | 说明 |
|------|----------|------|
| 仅按 toolCallId 路由结果 | ❌ 拒绝 | 会导致旧结果进入新 turn |
| toolCallId + turnId 联合校验 | ✅ 接受 | 基本安全 |
| 用户发新消息自动使旧 ask 失效 | ✅ 接受 | 推荐，避免竞态 |
| 失效回答作为新用户消息重入 | ✅ 部分接受 | 取决于产品是否允许“延迟回答” |
| 失效回答直接丢弃 | ⚠️ 可接受 | 体验较差但最安全 |

---

## 综合实现顺序建议

1. **先固化 session 层**：把 Redis 中的可变 `messages[]` 迁移为追加式 turn log，Redis 仅保留热窗口。
2. **再解耦 SSE**：运行状态独立，SSE 只读订阅。
3. **补 checkpoint + fork**：每 turn 结束生成 checkpoint，支持 fork/replay。
4. **最后 HITL 版本化**：给 pending tool call 加 turnId 与失效机制。

---

## 结论摘要

- **T1**：隐藏 coach **部分接受**——允许对用户不可见，但必须在内部审计流中可追踪、纯确定性、且不得覆盖安全约束。
- **T2**：fork/replay + compaction 冷存 + SSE 解耦全部接受。
- **T3**：HITL ask 必须绑定 turn 版本；用户新消息应使旧 pending tool call 失效。

**基线最终立场**：以不可变 turn log 为唯一真相源；可变视图、隐藏 coach、SSE 订阅都只是上层投影，必须能在审计层面还原。
