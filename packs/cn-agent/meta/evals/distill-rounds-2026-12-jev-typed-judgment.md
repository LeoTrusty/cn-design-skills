# Distill Validate — Jev / typed judgment + Deep Agents deploy

> 按 `meta/skill-distill/SKILL.md` **补做正式 Validate**（内容已落地；本表做合规回顾与缺口标注）。  
> **Pack:** `cn-agent` · **allow-new-block:** yes（用户要求 Jev 进 pack / 部署加深）  
> **原料（非权威）：** PersonWiki `JEV-USE-CASES.md`、`57-jev-mcp案例大全.md`、Harness 笔记、Agientry/LangChain Jev harness 文、[Deep Agents going-to-production](https://docs.langchain.com/oss/python/deepagents/going-to-production)  
> **权威权重：** 产品 SDK 文档与生产手册 > 社区案例目录 > 博客/面试文（只作场景启发）

## 旋钮

| 项 | 值 |
|----|-----|
| 平台范围 | vendor-neutral generic；Jev / server / local 进 providers |
| 自动落地 | 本表为 **事后 Validate**；修订见文末「缺口」 |
| Git | 未提交 |

---

## Validate 表

| # | Atomic claim | Triage | Authority / 正确性 | Default vs heuristic | 缓解阶梯（弱→强） | 强度 | Fork test | Landing | 已落地？ |
|---|--------------|--------|--------------------|------------------------|-------------------|------|-----------|---------|----------|
| 1 | Harness 灰区决策应用 **typed 输出**（有限 choice / 有序 score / 校准 yes-no），而非散文 LLM | ACCEPT | 与 TypeSafe System One 契约一致；社区 harness 用法同构 | **Default** for grey-zone gates | 规则 only → typed judge → +HITL → dual-LLM quarantine | 默认 | 去掉「Jev」仍成立 → **generic** | `cn-agent-typed-judgment/SKILL.md` | 是 |
| 2 | **确定性规则先跑**；模型只处理规则留下的灰区 | ACCEPT | JEV-USE-CASES 铁律；安全设计常识 | **Default** | 无规则 → 规则 → 规则+typed → 规则+typed+HITL | 默认 | generic | 同上 Options / How to apply | 是 |
| 3 | 主机映射答案为 **allow/ask/deny**（或 route/review）；**副作用只在 host** | ACCEPT | Jev 文档「决策边界在代码」；Agientry「choice ≠ permission」 | **Default** | 模型直接执行 → host 映射 → +HITL → +receipt/audit | 默认 | generic | SKILL + permissions 接线 | 是 |
| 4 | `confidence` / noul 是 **模型估计**，须用 **自有标注集** 校准阈值；≠ 正确率、≠ 授权 | ACCEPT | JEV-USE-CASES 铁律；评测工程常识 | **Default** | 盲信 confidence → 自有 JSONL 调阈值 → +人审抽样 | 默认 | generic | SKILL Clarify / Dos | 是 |
| 5 | Judge **超时/5xx**：不可逆路径 **fail-closed**（ask/deny），禁止 fail-open | ACCEPT | JEV 生产清单；工具门控实践 | **Default** on L2+；L0 可读可降级 | fail-open → ask → deny | 默认 | generic | SKILL stress / generic provider | 是 |
| 6 | 相关问题 **同一次** multi-question（同 state）以省时/$ | ACCEPT | JEV 铁律；成本启发式 | **Heuristic**（相关才批；无关勿硬塞） | 多次往返 → 批量同 state | 可选 | generic | SKILL Numbers / How to apply | 是 |
| 7 | **钉死 judge 模型版本**；升级走评估集 | ACCEPT | JEV 生产清单 | **Default** in prod | latest 盲追 → pin → pin+eval gate | 默认 | generic；版本号字符串 → **jev provider** | `providers/jev.md` + SKILL | 是 |
| 8 | Jev/TypeSafe SDK、recipes、定价、$0.042/M 等 | ACCEPT（映射）/ 部分 REJECT trivia | 厂商价目会变 | 定价 **仅 deep-dive/provider**，勿进 generic 默认 | — | 仅 provider / 勿当永恒事实 | **jev.md only** | `providers/jev.md`（未写死价格进 SKILL 正文 ✓） | 是（价格未写入 SKILL 正文） |
| 9 | 工具门控：传 **真实 tool+args**，不要 Agent 摘要；只读白名单可短路径 allow | ACCEPT | JEV §3；LangChain auto-mode middleware 同构 | **Default** for tool gate | 摘要进 gate → 原始调用串 → +注入筛 | 默认 | generic | SKILL + `jev.md` sketch；permissions 接线 | 是 |
| 10 | Typed judgment **不能**做精确算术/日期/ACL/真正执行 | ACCEPT | JEV 「别让 Jev 做」 | **Default** When NOT | — | 默认 | generic | SKILL When NOT | 是 |
| 11 | 场景百科（客服/招聘/发票/…全套 demo） | REJECT | 面试/案例目录非决策契约 | — | — | — | — | 不进正文；场景留在用户 Wiki | 是（未百科化） |
| 12 | 「高 confidence ⇒ 跳过 HITL / 等于授权」 | REJECT | 与 permissions ownership 冲突 | — | — | — | — | GUIDE 失败信号 #15 | 是 |
| 13 | 新建 `cn-agent-typed-judgment`（options 集合相对 permissions/orchestration 已分叉） | ACCEPT new-block | Fork：灰区「怎么问/怎么校准」≠ allowlist 本身 | — | — | — | new-block | 新 skill + ownership + triggers | 是 |
| 14 | 接线：permissions / orchestration / retrieval / runtime-cost / channels / obs | ACCEPT | 改变「何时 invoke」路由 | 接线为 **默认路由提示** | — | 默认 | — | 各 SKILL Related + design 顺序 | 是 |
| 15 | `thread_id` ⊥ per-run `context` | ACCEPT | Deep Agents going-to-production | **Default** hosted | 混在一个 bag → 分离 | 默认 | generic（去掉 LangGraph 名） | `run-lifecycle` + server.md | 是 |
| 16 | Checkpoint / resume / HITL pause；time-travel ≠ 不可逆 receipt | ACCEPT | 同上 Durability | Checkpoint **Default** long-run；time-travel **可选/ops** | 无持久化 → checkpoint → +lease | 默认 / time-travel 可选 | generic | run-lifecycle server | 是 |
| 17 | 生产 **不要** FilesystemBackend/宿主机 shell；用 sandbox；thread vs assistant 生命周期 + TTL | ACCEPT | 同上 WARNING + sandbox scope | **Default** prod | 宿主机 → sandbox → +TTL/清理 | 默认 | generic | run-lifecycle + permissions server | 是 |
| 18 | 多租户：端用户身份绑定工具/记忆；workspace RBAC ≠ end-user auth；短时凭证 / egress 注入 | ACCEPT | 同上 Multi-tenancy / credentials | **Default** multi-tenant server | 共享神钥 → 绑定 principal → +短时注入 | 默认 | generic | server providers | 是 |
| 19 | 双流：控制面 vs 生成面；SSE 偏 tokens；WS 偏双向/语音 | ACCEPT | 生产流实践 + going-to-production stream 用法 | **Heuristic under load**；小流量可单通道 | 单 socket 复用 → 分通道 → HTTP/2/心跳 | 压力下默认 / 小系统可选 | generic | run-lifecycle SKILL + server | 是（强度已写「under load」） |
| 20 | dispose viewer ≠ cancel run；webhook/cron 异步 | ACCEPT | 多端订阅常识 + 文档 async | **Default** | 关 tab 即杀 → 分离 cancel | 默认 | generic | run-lifecycle | 是 |
| 21 | LangSmith Managed / `langgraph.json` / 产品导览整页 | REJECT / 一行映射 | 厂商百科 | — | — | — | 禁止新 skill | server「Mapping note」only | 是 |
| 22 | jev-mcp 十二工具名逐条教程 | REJECT / EVAL-ONLY | 工具清单易变 | — | — | — | — | 不进 SKILL；可用 eval 场景以后补 | 未进正文 ✓ |
| 23 | UI diff / 量化交易等垂直 Jev 案例 | REJECT | 超出 agent 设计包或纯案例 | — | — | — | — | 不落 cn-agent | 是 |

---

## Default 绑架检查

| 风险 | 状态 |
|------|------|
| generic 是否变成「必须上 Jev」 | **通过**：正文写 typed judgment；Jev 为常见实现并链 `jev.md` |
| 是否把 Jev 定价写进 generic 默认 | **通过**：未写入 SKILL 正文 |
| 双流是否绑架所有 agent | **注意**：已标 under load；Validate 标为启发式 |

---

## 缺口 / 建议修订（Validate → 可选落地）

| 缺口 | 建议 | 优先级 |
|------|------|--------|
| A. SKILL 正文点名 Jev | **已做**（2026-12）：正文 vendor-neutral，实现见 `jev.md` | done |
| B. `jev.md` 价格免责 | **已做**：pricing/versions 以官网为准 | done |
| C. 前端订阅状态机 | **已做**：`run-lifecycle/references/deep-dive.md` | done |
| D. 本 Validate **未**重跑 with-skill eval | EVAL-ONLY：新题「tool-gate + Jev」可进 iteration-3 | 可选 |
| E. retrieval/channels 首轮 Validate 过简 | 已有摘要表；若要同等正式表可另开一轮 | 可选 |

**结论：** 已落地 claim **1–10、13–20** 通过正式 Validate；**11–12、21–23** REJECT 成立。缺口 A/B/C 已抛光关闭。

---

## 变更摘要（已存在于盘上）

- 新：`cn-agent-typed-judgment` (+ generic/server/local/jev + deep-dive)
- 加深：`run-lifecycle` / `permissions` server 部署段
- 接线：design、OWNERSHIP、triggers、GUIDE、多块 Related
- `run_checks`：14 skills 绿（以当时运行为准）

## Addendum — jev-mcp policy (user)

| Claim | Triage | Landing |
|-------|--------|---------|
| Prefer typed judgment in design; encourage Jev-shaped gates | ACCEPT | design guardrails + typed-judgment |
| Settled design may map to jev-mcp APIs | ACCEPT | `providers/jev.md` "Final binding only" |
| Deep jev-mcp tool encyclopedia in cn-agent | REJECT | link upstream only |

