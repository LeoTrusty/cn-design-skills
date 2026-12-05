# Distill — PersonWiki 面试题 (agent / harness / RAG)

**Sources** (under `PersonWiki/ai原理体系wiki/面试题/`):  
`09-大厂Agent面试必会题库`, `09-rag 优化`, `10-面试题库-RAG检索增强`, `31-RAG场景设计面试题` (ACL),  
`Harness_Engineering落地规范` (理念层), `Agent选型_Google官方12种设计模式指南`,  
`50-agent-system-architecture-summary-zh`, `55/56 deepagents` (subagent scope),  
`Agent主流学习路线` (pitfalls).  

**Skipped / REJECT raw:** frontend/Nest/RN 题库；`61` 装 skill 元文；`57` jev API 百科（pack 仍 API-last）；  
Harness 文中 CodeBuddy 脚本与产品专名；框架点名清单。

## Validate

| Claim | Landing | Strength | Verdict |
|-------|---------|----------|---------|
| ACL **pre-filter** in query (not post Top-K) | retrieval SKILL stress + deep-dive | **default** | ACCEPT |
| Parent-Child：检索粒≠生成粒 | retrieval options + deep-dive | default when precision+context tension | ACCEPT |
| RRF for hybrid rank fusion | retrieval deep-dive | default when scores incomparable | ACCEPT |
| Multi-hop 默认 Agent 编排，非向量连环跳；图谱后置 | retrieval trade-off + deep-dive | default | ACCEPT |
| Adaptive route (no-retrieve/FAQ/hybrid/agentic) | retrieval options | heuristic | ACCEPT |
| 两日抬召回：解析/切分→混合→rerank→改写→父子→换 embedding→图 | retrieval deep-dive | heuristic | ACCEPT |
| 压缩在 turn 间隙；结构化槽位+锚点 | memory stress + deep-dive | default | ACCEPT |
| 污染严重 → 新 session，只迁结构化状态 | memory stress | default | ACCEPT |
| 大工具目录：子集/检索工具/meta-describe；规则+FC 混合 | tool-protocol | default when catalog large | ACCEPT |
| JD 式工具描述 | tool-protocol dos | default | ACCEPT |
| Subagent 委派权限冻结；调用链 DFS；结构化 handoff | orchestration + permissions | **default** | ACCEPT |
| Host+specialists over Super-agent when tools diverge | orchestration | heuristic | ACCEPT |
| Harness = 唯一副作用执行者 | run-lifecycle | **default** | ACCEPT |
| ColBERT / 具体 embedding 品牌 / 框架点名 | — | trivia | REJECT |
| jev-mcp 工具百科 | — | API-last | REJECT (kept prior policy) |
| CodeBuddy sync scripts | — | vendor | REJECT |
| Golden 指标长列表 | observability already covers | redundant | REJECT / EVAL-ONLY |

**allow-new-block:** no  
**Fork test:** all ACCEPT claims survive without React/LangGraph/Milvus nouns → generic.

## Pack deltas

- `cn-agent-retrieval` SKILL + `references/deep-dive.md`
- `cn-agent-memory-context` SKILL + deep-dive
- `cn-agent-tool-protocol` SKILL
- `cn-agent-orchestration` SKILL
- `cn-agent-permissions-sandbox` SKILL
- `cn-agent-run-lifecycle` SKILL
