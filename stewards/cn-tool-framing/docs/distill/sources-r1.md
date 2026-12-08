# Sources R1 — surface-classes

| Source | 用到的决策信号 | 未搬（REJECT/DEFER） |
|--------|----------------|----------------------|
| [the-architect `cli-library-mcp` shape](https://github.com/Hainrixz/the-architect/blob/main/knowledge/shapes/cli-library-mcp.md) | Yes/No 消费者；CLI/lib/MCP 同 shape；与 SaaS/desktop/agent-app/browser-extension 分界 | Go 默认 track、完整 build order、MCP dual-era |
| [Postman: SDK vs CLI vs MCP](https://blog.postman.com/sdk-vs-cli-vs-mcp-a-dev-story/) | who calls / known-at-build / credentials / idle context 对照表 | 产品叙事 |
| [Scalar: MCP vs SDK](https://scalar.com/learn/mcp/mcp-vs-sdk) | 已知工作流→SDK；开放任务/多客户端→MCP | OAuth 细则 |
| [Tilo Mitra: MCP vs API vs CLI](https://www.tilomitra.com/blog/mcp-vs-apis-vs-clis) | CLI 对 Agent 友好；MCP 后置启发式 | — |
| [Fern: SDK vs CLI vs MCP](https://buildwithfern.com/post/sdk-vs-cli-vs-mcp-choosing-interface) | 三接口主消费者对照（页偶发 404，用检索摘要） | 营销站 |
| [EchoSift DevTool MVP](https://echosift.io/blog/minimum-viable-product-for-developer-tools/) | 可跑产物形态列表（支撑「主类必须可交」） | 二次调用/切刀 → R3/R4 |
| [ClaudeKit agentize](https://docs.claudekit.cc/docs/engineer/skills/agentize/) | CLI / MCP / companion skill 三角；shared core | monorepo 百科 → R2 |
| [Agent Skills overview / best practices](https://platform.claude.com/docs/intro/en/agents-and-tools/agent-skills/overview) | skill=渐进披露工作流知识 | 500 行体例（非本轮） |
| 本仓 `cn-sw-runtime-surface` | 边界：壳内 surface map 不归 framing | 不复制 options 表 |
| kimi-webbridge CLI→companion skill | Companion 很少单独 primary 的活例 | CLI 实现细节 |

本地摘录缓存（会话）：agent-tools 下 architect shape 全文。
