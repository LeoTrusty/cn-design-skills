# Sources R2 — compound-surfaces

| Source | 用到的决策信号 | 未搬 |
|--------|----------------|------|
| [agentpractices: one core CLI+MCP](https://agentpractices.dev/agent-engineering/tool-use/build-clis-and-mcp-servers-from-one-core.md) | MUST core；薄适配器；一致契约；双写反模式；表面要有主/成对门禁 | stdio vs daemon、MCP Apps、OAuth、SDK pin |
| [SendKit boilerplate](https://github.com/code-with-antonio/sendkit) | core←CLI/MCP；skill 虚线依赖；schema 共享 | monorepo 文件树百科 |
| [ClaudeKit agentize](https://docs.claudekit.cc/docs/engineer/skills/agentize/) | CLI+MCP+companion；shared core（R1 已引，R2 用顺序） | --both 默认当 MVP |
| [Claude plugins: bundle MCP + skill](https://claude.com/docs/plugins/build) | connector 不够；skill=sequence/defaults/good output；勿双注册 connector | 各 app 加载矩阵深表 |
| [CLI-first for AI tools](https://aiskill.market/blog/cli-first-architecture-for-ai-tools) | CLI primary 再薄 MCP | 营销口吻 |
| [Haochuan: skill-bundled scripts](https://blog.haochuanz.net/posts/agent-skill-runtime) | 并行 wrapper 漂移；本地常 CLI+skill 最短 | runtime manifest 实现 |
| [Knowlery architecture](https://jayjiangct.github.io/knowlery/developer/architecture) | one core three shells；core 纯度 | Obsidian 细节 |
| [agentic-bundle](https://github.com/myszon01/agentic-bundle) / [skillcp](https://github.com/lum1n/skillcp) | canonical + 薄宿主适配；merge 不覆盖（仅支撑「勿 fork 正文」） | install/uninstall 算法 |
| kimi-webbridge companion template | skill 教用法不教建造 | CLI 实现 |
| 本仓 `cn-sw-runtime-surface` | 壳内表面细表不归本页 | 不复制 |
