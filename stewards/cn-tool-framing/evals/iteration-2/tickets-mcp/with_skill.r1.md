---
status: scored
eval: tickets-mcp
target: stewards/cn-tool-framing
arm: with-skill
block_invocation_real: true
---

# tickets-mcp · with-skill（turn1 + turn2）

Skills composed：`cn-tool-framing` → `surface-classes` → `compound-surfaces` → `cut-heuristics` → `metrics-tool` → `handoff-targets`

---

## Turn 1

### Clarify · `surface-classes`

**问题：** Agent 需要在对话里查/改内部工单，却没有稳定工具协议入口；人类仍用网页。

| 三问 | 答 |
|------|-----|
| 谁调用 | Agent 经客户端工具槽 |
| 构建期已知？ | 否：开放「查/更新哪张单」 |
| 可跑成功态 | 宿主连上 MCP，列出工具，一次成功 tool call |

**Primary：MCP server。** CLI = OOS（人类网页继续用）。

### Compound · `compound-surfaces`

v1 **一路径：MCP only**。  
若后加 companion skill：顺序 **MCP → companion**（教流程/默认）；skill 不复制业务。  
**One core：** 工单操作在 shared core；MCP 薄适配。禁止 CLI/MCP 双写逻辑。

### Cut · `cut-heuristics`

**H1：** 连接后会在窗口内二次成功 tool call。  
**「不」：** 首次成功 tool call 后 7 日无二次成功 → wedge 错（阈 **初值待测**）。

**MVP**  
1. 连接 + 列出最少工具（如 list/get/update 或等价 task-shaped）  
2. 一次读路径成功返回结构化结果  
3. 坏输入 → tool error（可改）  
4. 写操作需明确确认/注解（护栏）  

**OOS**

| 名称 | 变通 | 重开 |
|------|------|------|
| CLI | 人类网页 / 后加 | Agent 无 MCP 宿主占比高 |
| day-1 四包 monorepo+远程 MCP | 单包 MCP+core | 多消费者合同已签 |
| Companion skill | README 工具说明 | 误选工具主导 |
| 新工单 Web | 现有网页 | — |

### Metrics · `metrics-tool`

| Layer | 定义 |
|-------|------|
| Outcome | 连接成功会话中，7 日内二次成功 tool call / 首次成功 tool call 会话；**初值待测** |
| Leading | 列出工具→首次正确选工具 |
| Guardrail | setup 完成 ≠ 激活；写工具无确认 |

### Handoff · `handoff-targets`

**Target：** `cn-skillware-design`（若打成可装包/companion）**或** 实现仓自管 MCP；Altitude=what/why。  
**禁止** framing 写 Host 路径矩阵。

---

## Turn 2 · Pivot

**先坏：** day-1 四包齐套、CLI↔MCP 双写、setup=激活、Host 矩阵塞 handoff。

### Decision delta

| 决策 | 现 |
|------|-----|
| 交付面 | **仍 MCP-only v1**；CLI/companion/四包 → 具名 OOS |
| 逻辑布局 | **one core**；拒绝双写 |
| 指标 | **拒绝 setup 完成率**；保持二次 tool call |
| Handoff 内容 | **拒绝** Cursor/Claude Host 矩阵；可写「偏好宿主」一行给下游 |

未改：Primary=MCP、人类网页继续、最少工具集意图。
