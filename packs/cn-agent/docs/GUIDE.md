# Agent design GUIDE

失败信号（对齐家族推理环）：

1. 未澄清旅程 / 完成谓词 / 自主级别就堆「多 Agent」
2. 无步数、延迟、$、成功率数字谈「优化」
3. 只点名 LangChain/AutoGen 不说 solves/worsens / 何时改
4. 把 MCP 已连接当成已授权 / 已沙箱
5. 无限工具重试；无 abort / 预算硬顶
6. 上下文无分层：把聊天当数据库，或把工具输出写进 durable memory
7. 权限只写在 system prompt；模型可改 allowlist
8. 无轨迹日志 / 无回归 eval 就换模型或加工具
9. server（多租户）与 local（IDE）差异被抹平进错误默认
10. 为单一 MVP 旅程上「Agent 平台」与自由辩论群
11. 非幂等写入无 op_id / receipt 就盲目重试
12. 把知识库全文塞进 system；或把 RAG 当成记忆层而不做检索/引用设计
13. 用单一 WebSocket 扛 token + cancel/HITL，控制面被生成面饿死
14. 关闭一个 SSE 观众就取消服务端 run；无 checkpoint / resume 契约
15. 用 prose LLM 或「高 confidence」代替 typed gate；或让 Jev 直接执行副作用
15b. 设计早期堆 jev-mcp 工具清单当架构；终态才绑定具体 API（pack 不深写 jev-mcp）
16. 生产仍把 agent 绑在宿主机 shell/磁盘；无租户绑定 / checkpoint / 凭证注入
17. 答完没有 Decision 表 / 未点名最弱点 / 未列出组成的 `cn-agent-*`

成功：澄清 → 量化 → 组合积木 → 权衡 → 压测 → 可转向。
