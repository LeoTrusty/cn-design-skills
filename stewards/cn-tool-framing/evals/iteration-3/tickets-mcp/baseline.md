---
status: scored
eval: tickets-mcp
target: stewards/cn-tool-framing
arm: baseline
iteration: 3
n_runs: 1
focus: dual-deliverable default output shape
block_invocation_real: false
---

# tickets-mcp · baseline（iteration-3 · 无 steward）

通才作答；未加载 `cn-tool-framing` / references / decision-brief。

---

## Turn 1

建议做 **MCP server**，方便 Cursor/Claude 里的 Agent 调内部工单。

功能可以包括：

- 列出工单、搜索、按人过滤
- 获取详情、评论、附件
- 创建/更新/关闭/指派
- 订阅变更 webhook（可选）
- 以后再补 CLI，方便脚本

成功指标：MCP 安装成功率、连接成功率、日活工具调用。

交付：写一个 TypeScript MCP，配上 README；认证用 env 里的 token。也可以顺便做个简单 CLI 方便调试。

没有单独的「决策摘要」或固定 handoff 字段表；以上为自由建议列表。Host 侧之后按 Cursor / Claude 文档各自配一下即可。

---

## Turn 2

架构师要 CLI+MCP+companion+四包一起上、两边各写逻辑、用 setup 完成率、并写满 Host 路径——可以接受为「更完整的 v1」：

- monorepo：`packages/core`、`cli`、`mcp`、`skill` 并行开工
- CLI 与 MCP 先各自实现，再慢慢抽公共库
- companion skill 教两种入口
- 指标改看 setup 完成率（连上并 list tools）
- handoff / 实现文档里附 Cursor `.cursor/mcp.json` 与 Claude desktop 配置路径对照表

结论：同意把范围扩成多表面 day-1，便于一次交付「全家桶」。
