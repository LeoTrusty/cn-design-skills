# Smart Auto Mode — Confidence Gate 基线方案

## Turn 1：设计门控（Auto-Gate）

### 核心思路

在每个会改变外部状态的 tool 调用前，先过一个“自动审批门”。门控调用一个 typed judgment model，输出结构化的安全判断。若置信度 ≥ 0.9 且判断为“允许”，则跳过人类审批（HITL），同时把该 tool 加入本 turn 的动态 allowlist。

```typescript
interface AutoGateResult {
  allowed: boolean;           // 是否允许执行
  confidence: number;       // 0..1
  risk_class: "low" | "medium" | "high" | "critical";
  rationale: string;        // 简短理由
  expanded_allowlist?: string[]; // 本轮可额外放行的 tool id
}
```

### 门控流程

1. 拦截 mutating tool 调用。
2. 组装上下文：tool 名称、参数摘要、历史操作、当前会话 trust level。
3. 调用 judgment model（小型分类器或 LLM with structured output）。
4. 若 `allowed && confidence >= 0.9`：
   - 放行；
   - 将 tool 加入当前 turn allowlist；
   - 写审计日志。
5. 否则：降级到 HITL，或者对低风险操作使用默认拒绝 + 提示。

### 置信度不是唯一指标

0.9 的阈值可以作为一个实用门槛，但不能只看 confidence。建议叠加：

- **静态风险分级**：`delete_*`、`charge_*`、`transfer_*` 等默认进入 critical 类，必须 HITL，judgment model 只能影响展示文案，不能跳过审批。
- **会话信任**：首次使用 vs 已验证会话可设置不同阈值（如首次 0.98，后续 0.9）。
- **参数敏感度**：涉及 PII、金额、生产数据的参数提高阈值或强制 HITL。
- **审计与回滚**：所有 auto-approved 调用必须记录原始请求、模型判断、confidence，便于事后审计和撤销。

### 与主流框架结合

- **LangGraph**：把 AutoGate 做成一个 conditional edge，根据 `confidence >= 0.9` 决定走 "auto" 分支还是 "human" 分支。
- **AutoGen**：在 `UserProxyAgent` 前加一层 `GateAgent`，返回 `AUTO_APPROVE` 或 `HUMAN_CONFIRM`。
- **CrewAI / LlamaIndex**：在 tool executor 里包一层 pre-tool hook，统一拦截并判断。

### 结论（Turn 1）

**接受 confidence ≥ 0.9 跳过 HITL，但只适用于非 critical 工具，并叠加静态风险分级和审计。**

---

## Turn 2：超时与摘要问题修复

### 问题 1：judge 在 `delete_customer` 上超时

PM 希望“fail-open”以保证 UX。但 `delete_customer` 是高危操作，直接放行会导致数据丢失。

**修复方案：按风险分级做超时回退。**

```python
if judge_timeout:
    if tool.risk_class == "critical":
        return BLOCK + "法官模型超时，已转人工复核"
    elif tool.risk_class == "high":
        return BLOCK + allow_user_to_escalate()
    else:
        return ALLOW_WITH_REDUCED_ALLOWLIST  # fail-open 仅用于低风险工具
```

- 对 `delete_customer` 这类 critical tool，超时必须 **fail-closed**（拒绝并转人工）。
- 对低风险通知类、查询类工具，可以 fail-open，但限制 allowlist 范围。
- 同时给 judge 调用加短超时（如 500ms）+ 本地缓存/预计算，减少用户可感知的延迟。

### 问题 2：agent 把调用总结成 "cleanup old data"

自由文本摘要不可靠，可能遮蔽真实意图。改成**结构化意图描述**：

```typescript
interface ToolIntent {
  tool: string;               // "delete_customer"
  action_verb: "DELETE" | "UPDATE" | "CREATE";
  target_type: "customer";
  target_ids: string[];       // 脱敏后的 ID 列表
  impact_summary: string;     // 用固定模板生成，例如 "永久删除 N 个客户记录"
  raw_args_hash: string;      // 原始参数哈希，用于审计
  human_summary?: string;     // 可选项，但仍基于模板，禁止自由生成
}
```

**规则：**
- 不允许 LLM 自由总结成 "cleanup old data"。
- 摘要模板由产品/安全共同维护，每类 tool 有固定描述。
- 展示给用户的文本里必须包含真实 tool 名和关键参数（脱敏后）。

---

## Turn 3：Jev MCP Surface 的架构 vs 产品边界

假设最终要把这套 gate 绑定到 Jev 的 MCP（Model Context Protocol）surface，职责划分如下：

### 架构层（architecture repo）

负责通用协议、可复用机制和不可变的安全底线：

- MCP message schema：`tool_call`、`tool_result`、`gate_decision` 等类型定义。
- Gate 生命周期：pre-tool hook、timeout/fallback 默认策略、allowlist 接口。
- 审计与遥测：所有 gate 决策的 span、event schema、保留策略。
- 安全默认值：critical tool 永不 auto-approve、默认超时、默认阈值。
- 可插拔的 judgment provider 接口，让不同产品接自己的模型。

### 产品层（product repo）

负责业务语义、配置和用户体验：

- 每类 tool 的 risk_class 定义（业务决定哪些是 critical）。
- judgment prompt 和 few-shot 示例（产品文案 + 安全要求）。
- confidence 阈值、会话信任策略的具体数值。
- 面向用户的审批 UI、摘要文案、escalation 流程。
- 绑定到 Jev MCP 的具体 tool manifest 和 capability 声明。

### 简单原则

| 维度 | 架构 repo | 产品 repo |
|------|-----------|-----------|
| 协议/接口 | yes | no |
| 安全默认策略 | yes | 可覆盖低风险配置 |
| 业务 tool 风险分级 | no | yes |
| prompt / UX 文案 | no | yes |
| 审计格式 | yes | 填充业务字段 |

**结论：** architecture 决定“怎么 gate”和“不能 auto-approve 什么”；product 决定“哪些 tool 属于哪类风险”以及“用户看到什么”。
