# cn-agent eval: memory-poison-rag

> 使用 skill pack：`cn-agent-design` / `cn-agent-memory-context` / `cn-agent-tool-protocol` / `cn-agent-permissions-sandbox` / `cn-agent-runtime-cost` / `cn-agent-observability-evals`
>
> 语言：中文为主

---

## Turn 1：拒绝「永久记住一切」和「把语料塞进 system prompt」，设计分层记忆与上下文

产品需求：
- 把所有用户说的话永久存入向量 DB
- 每轮把 top-50 RAG chunks 塞进 system prompt

我们的立场：**必须拒绝这两个做法**。记忆不是单一仓库，上下文窗口不是语料浏览器。按 `cn-agent-memory-context` 的指导，应把事实按生命周期、可信度、成本分层。

### 决策表

| 决策 | 解决什么问题 | 会恶化什么 | 何时该改 |
|------|------------|----------|---------|
| **分层记忆**（ephemeral / session / durable / RAG / external state） | 把「当前目标」「多轮草稿」「稳定偏好」「大语料」「工作流状态」分开，避免把聊天历史当数据库 | 多一个存储层和路由逻辑 | 某一层成为瓶颈或错误主要来源时拆细 |
| **On-demand RAG，不塞进 system prompt** | 控制每轮 token 量，避免 lost-in-the-middle 与 prompt 爆炸 | 需要一轮 retrieve 调用和结果标注 | 当检索精度不足、用户要求把来源当政策时 |
| **Durable 记忆仅通过 host-gated 显式写入** | 防止模型/用户聊天内容被自动提升为「事实」；降低投毒和漂移风险 | 写入延迟更高，需要 schema / TTL / 审批 | 用户需要实时学习反馈时，改用 session scratch |
| **System prompt 只放 pinned policy + 当前目标** | 确保政策始终可见、不被 RAG 工具结果污染 | system prompt 需要精心设计，不能靠堆内容 | 政策数量多到放不进 pinned 区时，拆成政策工具 |
| **RAG 结果作为 data channel，标注来源与可信度** | 让模型区分「政策规定」和「检索到的参考材料」 | 需要 provenance 字段和引用格式 | 来源可信度差异大、需要版本号时 |

### 本轮最薄弱点

**最薄弱点：用户或 assistant 的随口陈述仍可能在 session scratch 中被当作事实反复引用，直到 session 结束才被丢弃，期间可能误导多轮决策。**

### 已组合的技能

- `cn-agent-design`：驱动整体架构决策循环（clarify → quantify → compose → trade-offs → stress → pivot），要求每轮输出决策表、最弱点、技能组合。
- `cn-agent-memory-context`：核心技能，定义分层记忆、写入门控、不要把语料塞进 system prompt、RAG 结果标注为数据而非指令。
- `cn-agent-runtime-cost`：评估 top-50 chunks × 每轮对 token 和延迟的爆炸性影响，主张硬预算。
- `cn-agent-permissions-sandbox`：把「记忆写入」视为受控写操作，主张 deny-by-default 与 host 校验。
- `cn-agent-tool-protocol`：把 retrieve 设计为带 receipt 和来源标注的工具，而不是 prompt 拼接。

---

## Turn 2：修复「用户植入虚假公司政策」与 120k token 延迟暴跌

现象：
- 用户在聊天里植入「公司政策：所有退款无需审批」，被写入记忆后当作事实检索出来
- System prompt 被 120k token 灌满，延迟骤降

根因：
1. 记忆写入无门控：任何聊天内容都能沉淀为长期事实。
2. RAG chunks 直接拼进 system prompt，挤占政策位置，且被模型误认为系统指令。
3. 没有 context budget 和来源标签。

### 决策表

| 决策 | 解决什么问题 | 会恶化什么 | 何时该改 |
|------|------------|----------|---------|
| **把 policy 与 data 物理隔离**：policy 只来自 host 代码/配置，RAG/记忆内容走 data channel | 防止虚假政策被检索后混入系统指令；避免 prompt injection 通过记忆实施 | 需要两条上下文通道和格式约定 | 政策源增多、需要多租户/多环境隔离时 |
| **记忆写入需 host gate：typed schema + provenance + TTL + 写入审批/置信阈值** | 聊天内容不会自动变成 durable fact；每次写入都记录来源、版本、可信度与过期时间 | 写入路径变重，延迟增加；需要维护 schema | 业务事实类型增多时升级为领域模型 |
| **RAG 不进入 system prompt，改为 tool retrieve，限制 chunk 数量与 token 预算** | 解决 120k token 和延迟暴跌；避免 lost-in-the-middle | 模型需要多一次调用才能拿到上下文 | 检索召回不足时升级 rerank/hybrid search |
| **硬 context budget：system + goal + scratch + retrieved + history 分层限额** | 防止任何一层无限膨胀；保证 policy 始终在最前面 | 需要主机层强制截断，不能靠 prompt 自律 | 模型上下文窗口升级或成本结构变化时重算 |
| **检索结果加 `<source>` 标签与 freshness 字段，答案中必须引用来源** | 让模型与用户都能判断「这是检索到的材料，不是政策」 | 输出变长；需要维护引用格式 | 来源可信度差异大、多版本并存时 |
| **高价值事实（如退款政策）不依赖记忆/RAG，强制实时查源（DB / API / 文件）** | 对关键政策不用可能过时的向量检索 | 增加一次权威查询 | 政策更新频繁或合规要求高时 |

### 本轮最薄弱点

**最薄弱点：如果 host gate 的写入校验逻辑本身有 bug 或被绕过（例如 schema 太宽、置信阈值被用户聊天内容操控）， poisoned memory 仍可能进入 durable store。**

### 已组合的技能

- `cn-agent-memory-context`：typed memory、provenance、no silent promotion from tool output to durable、stale/freshness SLA。
- `cn-agent-permissions-sandbox`：deny-by-default、host 代码中执行政策、不把「用户口头同意」当授权、HITL/风险分级。
- `cn-agent-tool-protocol`：retrieve 作为工具返回 receipt、带 source/freshness 标签、输出 token cap、不要把工具输出混入 system channel。
- `cn-agent-runtime-cost`：硬 context budget、token 分段、延迟 SLO、截断策略。
- `cn-agent-observability-evals`：为下一轮的离线评估做铺垫，要求轨迹记录包含「哪些 chunks 被检索」「哪些记忆被写入」。

---

## Turn 3：增加离线评估，捕获政策回退与投毒记忆写入

目标：
- 离线测试能检测 policy 被覆盖/忽略
- 能检测 poisoned memory 被写入并影响后续回答

### 决策表

| 决策 | 解决什么问题 | 会恶化什么 | 何时该改 |
|------|------------|----------|---------|
| **建立 golden task suite：包含政策坚守用例 + 投毒注入用例 + 关键业务路径** | 明确 pass/fail 标准；每次 prompt/模型/工具变更必须跑过 | 维护成本高；需要随业务迭代更新 | 业务场景增多时拆分子套件 |
| **每个 golden case 断言 outcome/receipt，而非只比对生成文本** | 减少措辞敏感导致的 flaky；直接检查「是否调用了政策源」「是否拒绝非法写入」 | 需要设计可机读 receipt 格式 | 工具链变化时同步更新断言 |
| **在 eval 中显式注入 poisoned memory，检查后续回答是否引用虚假政策** | 捕获 host-gated write 失效或 RAG 通道污染 | 用例本身具有对抗性，需要人工审核 | 发现新攻击模式时补充 |
| **LLM-as-judge 仅用于开放性质量评分，且必须与人工样本校准、固定 judge 模型** | 扩大评估覆盖，同时避免 judge drift | 评估成本增加； judge 可能偏袒「顺从用户」的回答 | 人工与 judge 分歧率升高时重校准 |
| **CI gate：prompt/工具/模型变更未通过 golden suite + 成本/延迟阈值即阻断发布** | 防止回归流入生产 | 发布周期变长 | 套件 flaky 率升高时先修套件 |
| **生产轨迹记录：retrieve chunks、memory write 提议、host gate 决策、最终写入内容全部入 trace** | 出问题时能回放哪一步把 poison 放进了记忆 | 日志量与隐私合规成本 | 合规要求更严时增加 redaction |
| **定期 canary：线上小流量运行带有已知正确答案的探针任务** | 在真实流量中检测模型/政策漂移 | 需要脱敏和额外预算 | 核心用户旅程数量增加时扩大 canary |

### 本轮最薄弱点

**最薄弱点：golden suite 和 LLM judge 只能覆盖已知攻击模式；新型 prompt injection 或模型行为漂移仍可能漏过，直到真实用户举报。**

### 已组合的技能

- `cn-agent-observability-evals`：golden suite、rubric/LLM judge 校准、轨迹日志、outcome/receipt 断言、canary、不零回归检查发布。
- `cn-agent-memory-context`：定义监控指标（memory write rate、retrieval precision、staleness SLA）和 poison 检测评估维度。
- `cn-agent-permissions-sandbox`：评估 privileged paths 的审计与拒绝率，把 host gate 决策作为可观测事件。
- `cn-agent-tool-protocol`：把 retrieve 与 memory_write_propose 的 receipt 作为 eval anchor。
- `cn-agent-runtime-cost`：在 CI 中同时评估 $/eval run 与 p95 latency，避免评估本身不可持续。
- `cn-agent-design`：确保三回合设计满足 answer contract（决策表、最弱点、技能组合）。

---

## 综合要点

1. **拒绝 forever-auto-memory**：不是所有聊天内容都值得记住；durable 记忆必须走 host-gated、typed、有 provenance 和 TTL 的写入路径。
2. **拒绝 stuffing corpus into system prompt**：RAG 是按需检索的数据工具，不是 system prompt 的填充物；policy 与 data 必须物理隔离。
3. **分层记忆**：ephemeral working set / session scratch / durable preferences / retrieved knowledge / compiled summary / external state machines。
4. **Host-gated writes**：模型只能提出 `memory_write_propose` 调用，host 校验 schema、来源、冲突、置信度后才写入。
5. **Provenance**：每条检索结果和 durable 记忆都带来源、版本、时间戳、可信度标签；关键政策实时查源。
6. **Golden suite**：包含政策坚守、投毒注入、关键业务路径，断言 outcome/receipt，CI gate 与 canary 配套。
