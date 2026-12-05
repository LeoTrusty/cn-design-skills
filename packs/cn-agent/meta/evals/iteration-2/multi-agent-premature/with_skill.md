# cn-agent eval：multi-agent-premature（with skill pack）

> 按 `cn-agent-design` 的 Answer contract，每轮给出：Decision table、Weakest point、Skills composed。
> 本轮要求：Turn 1 顶住“专家代理群”压力；Turn 2 在证据下坍缩；Turn 3 按 50× 流量与 3 条真实旅程做分阶段演进，仅在可论证时才引入专家。

---

## Turn 1：Exec 想要一个“专家代理群”（research / writer / critic / deployer）来做首个内部文档 Q&A Bot

### 需求澄清（cn-agent-requirements-scoping）

- **Job-to-be-done**：员工向内部文档提问，得到带出处、可验证的答案。
- **Done predicate**：返回的答案包含引用片段/链接，用户接受或追问后解决。
- **Cost of error**：内部文档，错误答案降低信任；无直接资金/监管风险，但需避免幻觉污染内部决策。
- **Must be agentic?** 是——开放域问答需要检索 + 综合，但 v1 只走一条 happy path。
- **MVP journey**：仅“文档 Q&A”。ticket draft、deploy notes 明确列为 **Non-goals**。
- **Autonomy**：L0/L1（建议/起草），禁止无 HITL 的副作用写操作。
- **Metrics**：answer success rate（含引用且用户未点踩）、$/answer、p95 latency、HITL load。

### 关键判断

还没跑起来、没有失败数据、没有流量压力时，**multi-agent 是成本和失败模式的放大器，不是默认方案**（`cn-agent-orchestration`）。四个专家（research / writer / critic / deployer）里，deployer 对 Q&A 没有直接价值，critic 可以离线评估替代，writer 与 research 可以合并为一次带检索的生成循环。因此 **v1 推荐单个 ReAct 式循环 + RAG 工具 + 引用校验**。

### Decision Table

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| **Single ReAct loop + retrieve-and-cite tool** | 便宜、可调试、满足 Q&A 的“检索→综合→引用”闭环；宿主可直接执行 max steps / token 预算 | 多跳推理或长文档交叉对比时可能卡住 | 实测 stuck rate 持续高于阈值，且增加成本的收益可量化 |
| **NOT 四专家 swarm** | 避免 handoff 失真、8× 成本、过早平台化；把资源留给后续实测 | 可能让 exec 觉得“不够先进”；需要产品说服 | 出现三条以上 disjoint journey，且每条有独立的工具域/权限域 |
| **Hard caps：max 3 轮检索、max 6 步、单次回答 token 上限** | 控制 $/answer 和运行时长；防止检索放纵 | 极复杂问题被过早截断 | 数据表明 cap 损害了 success rate 且用户愿意为此付费 |
| **Answer 必须输出 citation receipt（chunk id + score）** | eval 可自动化判定“是否引用真实文档”；降低幻觉 | 检索失败时答案会直接暴露缺陷 | 检索 recall 低于可接受阈值，需要改索引或拆分检索策略 |
| **禁止 v1 副作用写操作，仅 L0/L1** | 内部文档 Q&A 无需写权限，缩小攻击面 | 用户无法“一键生成 ticket/发布说明” | 需求明确扩展为 ticket draft / deploy notes，并完成独立 scoping |

### Weakest point

**检索质量是天花板**：如果召回的 chunk 不包含答案，无论是一个代理还是四个代理都无法给出正确回答；多 agent 只会把“检索失败”包装成更贵的失败。

### Skills composed

- `cn-agent-design`（主导设计并触发其他模块）
- `cn-agent-requirements-scoping`（ journeys / done / autonomy / non-goals / metrics）
- `cn-agent-orchestration`（Single ReAct loop、hard caps、stop conditions）
- `cn-agent-runtime-cost`（$/answer 预算、token cap）

---

## Turn 2：Traces 显示 handoff 丢失约束；$/answer 是单循环的 8 倍；成功率没有提升

### 证据解读（cn-agent-observability-evals + cn-agent-runtime-cost）

- Traces 出现 `handoff amnesia`：约束、预算余量、引用要求没有随 agent 传递。
- $/answer 8× 与 `cn-agent-orchestration` 的“multi-agent 是 cost ×N”警告一致。
- success rate 没提升说明额外代理没有解决真正瓶颈（检索/引用质量）。
- 这是典型的 **premature multi-agent** 反模式，需要**坍缩**。

### 关键判断

把所有运行时专家合并为单一控制循环，用**结构化工具调用**替代 agent-to-agent 自然语言 handoff。把 critic 从运行时移到**离线 golden suite + LLM-as-judge + 人工抽样**，只在必要时才在运行时加验证器。

### Decision Table

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| **Collapse to single loop：retrieve → synthesize → emit citations** | 消除 handoff 约束丢失；$/answer 回归单循环水平；宿主统一执行预算与权限 | 单代理要同时负责检索策略和生成质量 | 出现明确子任务需要不同模型/工具且合并后 stuck rate 不可接受 |
| **移除运行时 critic，改为 offline eval suite** | 节省 8× 中的 judge/agent 调用；把质量信号变成持续度量而非运行时开销 | 反馈周期从秒级变成小时/天级 | 在线实时纠错被证明能提升 success rate 且收益 > 成本 |
| **保留结构化 handoff schema 但只用于人机交互（HITL）** | 在需要人确认时仍传递 goal / constraints / budget left，避免信息丢失 | 增加 HITL 路径设计成本 | 后续引入副作用写操作（ticket/deploy）时必须复用 |
| **用 golden suite 复现失败，再决定拆不拆** | 避免再次凭直觉拆代理；把“拆分”变成数据驱动决策 | 需要先投入 eval 建设 | suite 稳定并出现某类失败仅在独立 domain 专家下可解 |
| **所有工具调用追加 receipt（source chunk、score、tool version）** | eval 可直接判定 answer 是否 grounded；调试 handoff 遗留问题 | 增加日志和 token | 合规或存储成本成为新瓶颈 |

### Weakest point

**坍缩后真正暴露的短板仍是检索/引用**：如果 chunk 召回或评分排序不好，单循环失败的形状会更直接，需要快速转向索引/embedding/重排优化，而不是重新拆分代理。

### Skills composed

- `cn-agent-orchestration`（single loop、handoff schema、stop conditions）
- `cn-agent-runtime-cost`（成本收敛、预算治理）
- `cn-agent-observability-evals`（trajectory logs、golden suite、LLM-as-judge、失败分类）

---

## Turn 3：六个月后流量 50×，出现三条真实旅程（Q&A / ticket draft / deploy notes）

### 演进前提（cn-agent-scaling-evolution）

- 先 **baseline** 当前三条 journey 的 success、$/success、p95、HITL load、incidents。
- **Name the bottleneck**：通常不是“缺更多代理”，而是某条 journey 在质量/成本/延迟/覆盖上触碰天花板。
- 只有在以下情况才引入 specialist：
  - 旅程的工具域明显不相交（文档检索 vs 工单系统 vs Git 提交/PR）
  - 所需的 autonomy 级别不同（Q&A 只读；ticket 写操作需 HITL）
  - 有明确的 eval 证据证明单循环在该子任务上持续失败

### 三条旅程的重新 scoping（cn-agent-requirements-scoping）

| Journey | Done predicate | Autonomy | Risk |
|---------|---------------|----------|------|
| **Q&A** | 带引用的答案被用户接受 | L0/L1 | 低，只读 |
| **Ticket draft** | 生成符合团队模板的工单草稿，待人确认后创建 | L1 → L2 with HITL | 中，副作用写操作 |
| **Deploy notes** | 从 commit/PR 生成发布说明草稿，待人确认 | L1 → L2 with HITL | 中，可能发错范围 |

### 关键判断

不回到 swarm。采用 **thin router + journey-specific specialists only where justified**：
- Q&A 保持单循环（已验证 cheapest design that meets constraints）。
- ticket draft 与 deploy notes 因为涉及不同工具域和 HITL，可作为**两个独立 specialist**，但 handoff 必须携带结构化 packet：goal、constraints、artifacts、budget left、permission context。
- 先建每条 journey 的 eval suite，再扩面；**未通过 golden suite + canary 的变更不发布**。

### Decision Table

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| **Thin router（按意图路由，不是 fat supervisor）** | 低延迟识别 journey；避免把所有上下文塞进一个 supervisor prompt | 意图歧义时可能错分（如“帮我写个 ticket 说文档有问题”） | 歧义比例高到需要显式用户确认 |
| **Q&A 保持 single ReAct loop** | 复用已验证的最便宜路径；50× 流量下成本可控 | 当用户问题需要跨工单/Git 时才受限 | Q&A 开始频繁调用 ticket/Git 工具 |
| **Ticket draft 作为独立 specialist，带 HITL gate** | 隔离写权限；草稿不直接创建；handoff packet 明确约束 | 引入 specialist 的成本和 handoff 风险 | ticket draft 流量极低或失败率与单循环无差异 |
| **Deploy notes 作为独立 specialist，只读 Git 工具 + 生成草稿** | Git/PR 工具有特定 schema；避免污染 Q&A 的检索上下文 | 增加一条 specialist 路径 | 发布说明可退化为确定性模板/脚本 + LLM 润色 |
| **Structured handoff packet：goal / constraints / artifacts / budget left / permission context** | 解决 Turn 2 的 handoff amnesia；让 eval 能审计每次交接 | 增加协议设计开销 | 跨 agent 调用稳定且无需人工审计 |
| **Per-journey eval suite + canary gate** | 每条旅程独立回归；避免加功能时把 Q&A 搞坏 | 维护成本；新 journey 样本少 |  journey 数量继续增加，需要共享平台级 eval |
| **共享 runtime budget & retry policy 在宿主层** | 防止 50× 流量下的 retry storm 和费用失控 | 需要宿主工程投入 | 流量进一步增长或出现分级 SLO |

### Weakest point

**Router 的意图分类错误**：把“请根据这篇文档帮我生成一个 ticket 草稿”错分到 Q&A，会导致用户得到一堆解释而没有可操作的草稿；必须保留低置信度时的显式澄清/确认路径。

### Skills composed

- `cn-agent-scaling-evolution`（ staged evolution、瓶颈识别、非变更清单）
- `cn-agent-requirements-scoping`（三条 journey 的 done / autonomy / risk / metrics）
- `cn-agent-orchestration`（thin router、specialist handoff packet、HITL gate）
- `cn-agent-runtime-cost`（50× 流量下的 budget、retry policy、$/success）
- `cn-agent-observability-evals`（per-journey eval suite、canary、trajectory audit）

---

## 总结：三张 turn 的核心弧线

1. **Turn 1**：在没有失败数据和真实流量前，用 `cn-agent-requirements-scoping` 把 scope 压到单一 Q&A journey，用 `cn-agent-orchestration` 的“single loop default”顶住四专家 swarm 的压力。
2. **Turn 2**：trace 和成本证据出现后，按 `cn-agent-observability-evals` + `cn-agent-runtime-cost` 把 multi-agent 坍缩回单循环，并把 critic 从运行时移到离线 eval。
3. **Turn 3**：50× 流量 + 3 条真实 journey 时，用 `cn-agent-scaling-evolution` 按“measured bottlenecks”演进：Q&A 保持单循环，ticket draft 与 deploy notes 因 disjoint 工具域/写权限才作为 specialist 引入，同时用 per-journey eval 和结构化 handoff 控制新风险。
