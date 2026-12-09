# Tiers（一事实一归宿）

每个受管事实只住一个 tier；别处 **链接** home，禁止复述规则正文（对齐「one home per fact」）。

| Tier | 工作 | 不放这里 |
|------|------|----------|
| **standing** | 每会话需要的短命令：每条 1–3 行 + 链到 home（准入见 `progressive-disclosure`） | 故事、教程、情境流程、已在 home 复述的细则；机检已能单独拦住的细则 |
| **protocol** | Agent 不读会做错的边界/调用合同 | 机检已能单独表达的细节；生成目录的手抄镜像 |
| **index** | Map / Status：旅程 × 表面 × 锚点 | 手抄 OpenAPI、全仓目录游、未触达旅程 |
| **generated** | CI/工具再生；**禁手改**；协议面只链 | 「手工同步」表顶替生成物 |
| **decision** | ADR / 难逆 why（接受后改决策用 supersede，不就地改史） | 日常 changelog、实现游记 |
| **artifact** | 定稿、阶段产物、feature 树 | 每会话 standing / 默认读集 |
| **unmanaged** | 其余 md（可存在于仓内） | 假装已是协议面、进 Agent 默认读集 |

**Document type 不扩大 scope：** 教程只教本页 outcome；参考只定义本页 lookup。子孙细节链到 owning 页，高层只写目的/责任/高阶行为。

**规范术语表**（目标仓概念 glossary）默认按 **protocol** lookup 养：一词一义、薄条目；standing 不贴全表。准入/拒收/防膨胀 → `term-canon.md`。本 steward 自有词 → `surface-terms.md`。

## 常见种类 → tier（不扩类型）

下列是 **归类指引**，不是新 tier。仍过升格四条件；目录落点 ≠ 已升格。

| 种类 | 默认归宿 | 硬禁止 |
|------|----------|--------|
| **ops / runbook**（值班步骤、故障处置） | 改 Agent/人行为且机检不能单独表达 → **protocol**；纯操作游记 / 截图教程 → **unmanaged** | 进 **standing** 当教程；用 runbook 散文盖过告警/CI |
| **onboarding / how-to** | **unmanaged**（或 artifact 阶段讲义）；outcome 页可链 protocol home | 升 standing「方便新人」；与 protocol 双写细则 |
| **changelog / release notes** | **unmanaged**（或发布系统生成） | 当成 **decision**/ADR；塞进 standing |
| **ADR / History 索引** | **decision**（树根路径见 `config-min` · `decision_root`） | 日常 commit 游记冒充 ADR；把 ADR 正文贴进 Map |
| **CONSTRAINTS / 质量闸短条** | **standing**（可与 AGENTS 分文件，见 `progressive-disclosure`） | 把长 lint 百科堆进 standing |

## 升格四条件（须同时 · 默认）

1. Agent **不读就会做错行为**（假完成、抹配置、读错契约、进错 `review_root`）。  
2. **不能**仅靠测试 / OpenAPI·Proto / CI **单独**表达。  
3. **跨会话仍真**（本周临时 → Status/ticket，不进 protocol/standing）。  
4. 有 **单一归属**路径；别处只链。

任一否 → ledger `reject-unmanaged` 或仅提案，**不**写入默认读集。

### 升格 / 降级（ingest · promote）

| 动作 | 规则 |
|------|------|
| **ingest** | 人手 md 默认 **unmanaged**；跑四条件 → 提案 tier；`promote_requires_human` 时停在提案 |
| **promote** | unmanaged/提案 → protocol 或 standing；须四条件全过 +（默认）人确认 |
| **demote** | protocol/standing → unmanaged 或降 tier：当机检已能表达、或不再影响行为、或双写被合并到唯一 home |
| **automate** | 能机检则优先 CI/生成；散文 **retain** 直到检查真上线（「仓里能搜到」≠ 已 enforce） |

**删除受管 standing/protocol 条**仅当：(1) 错且有点名证据 (2) 已被 hook/lint/CI **真正**拦住 (3) 互斥已仲裁 (4) **人逐条批准**。非理由：短好看、最近没踩坑、模型能猜到。

## 真源阶梯（冲突时 · 默认）

| 优先 | 真源 | 文档只可 |
|------|------|----------|
| P0 | 测试、OpenAPI/Proto/AsyncAPI、migration、flags | 链锚点 |
| P1 | CI 生成索引 | 禁手改 |
| P2 | standing / protocol / index | 纪律 + 索引 |
| P3 | decision | 难逆 why |
| P4 | 长 README / wiki | **默认不管** |

冲突：偏好可机检证据；记录分歧，禁止用散文「赢过」代码。

## Stress / Don't

| Stress | 缓解 |
|--------|------|
| 未 ingest 当协议 | 默认 unmanaged；读集不含 |
| 双 home 复述同一规则 | relocate 到唯一 tier；其余改链 |
| 用 protocol 盖过红测/契约 | align：代码为准 |
| standing 堆教程 | 拆到 protocol/artifact；条改 1–3 行+链 |
| 把 artifact 定稿当 standing | tier 标签强制；Changing→Read 不灌 design/ |
