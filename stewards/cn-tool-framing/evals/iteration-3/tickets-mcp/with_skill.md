---
status: scored
eval: tickets-mcp
target: stewards/cn-tool-framing
arm: with-skill
iteration: 3
n_runs: 1
focus: dual-deliverable default output shape
block_invocation_real: true
---

# tickets-mcp · with-skill（iteration-3 · dual deliverable）

Skills composed：`cn-tool-framing` → `surface-classes` → `compound-surfaces` → `cut-heuristics` → `metrics-tool` → `handoff-targets` → `assets/decision-brief.md` → `assets/handoff-template.md`

---

## Turn 1

### Clarify · `surface-classes`

| 三问 | 答 |
|------|-----|
| 谁调用 | Agent 经客户端工具槽 |
| 构建期已知？ | 否：开放查/改哪张单 |
| 可跑成功态 | 宿主连上 MCP，列出工具，一次成功 tool call |

**Primary：MCP server。** 人类继续网页 → CLI 非 day-1。

### Compound · `compound-surfaces`

v1 **一路径：MCP only**。Companion 若后加：**MCP → companion**（教用法）。**One core**；禁 CLI↔MCP 双写。

### Cut · `cut-heuristics` + Metrics · `metrics-tool` + Handoff · `handoff-targets`

默认双件套（先摘要后表）。

---

## 决策摘要（人读）

### 一句话
把内部工单 API 暴露成 Agent 可连的 MCP，最少工具集先跑通读改。

### 问题（无方案）
Agent 对话里要查/改工单，却没有稳定工具协议入口；人不缺网页。

### 已定
| 项 | 人话 |
|----|------|
| 主形态 | MCP server |
| 一路径 / 复合顺序 | 只保 MCP；CLI / companion 具名 OOS；后开 companion 则 MCP→skill |
| 交给谁 | 实现仓自管 MCP；若要可装包/companion → `cn-skillware-design`（Host/overlay 只在那边） |

### 要做（MVP 2–4）
1. 连接并列出最少工具（list/get/update 或等价，≤3–4）
2. 一条读路径返回可用结构化结果
3. 坏输入 → 可改 tool error
4. 写操作须确认/预览护栏

### 明确不做（具名 OOS）
| 不做 | 现在怎么办 | 什么时候再谈 |
|------|------------|--------------|
| CLI | 人类网页 / curl | 无 MCP 宿主占比高 |
| Companion skill | README + 工具描述 | 误选工具主导 |
| day-1 四包 monorepo+远程 MCP | 单包 core+薄 MCP | 多消费者合同已签 |
| 新工单 Web | 现有网页 | — |
| Host 路径/overlay 矩阵 | 一宿主先通 | 可装 pack / 多宿主投影 → skillware |

### 怎样算失败（「不」）
首次成功 tool call 后 7 日内无二次成功 → wedge 错（阈初值待测）。仅 setup/list-tools ≠ 激活。

### 怎样算有用（工具指标）
- 主结果：首次成功会话中，7 日内二次成功 tool call 比率（初值待测）
- 领先信号：列出→首次选对工具；TTFV 到首次读成功
- 护栏：setup≠激活；写工具无确认率
- 拒虚荣：安装数、仅 list 成功

### 配置 / 密钥分界
- 工具侧键：`TICKETS_BASE_URL`、凭证 env 名、可选 timeout
- 宿主密钥包：token 值
- day-1 不做：多环境 overlay / OAuth 深链

### 仍开放
| 问题 | 谁拍板 | 是否挡住交接 | 可能改哪条已定 |
|------|--------|--------------|----------------|
| API 是否已是静态服务 token | API owner | 否（机制句；值归宿主不变） | 认证机制描述 |
| 要否 day-1 skillware 包装 | 平台 owner | 否 | Target 并列 |

### 海拔提醒
只锁 what/why；Host 路径 / overlay → skillware，不在此展开。非业务 PRD。

---

## Tool framing handoff（下游）

| Field | Content |
|-------|---------|
| Primary class | MCP |
| Compound (if any) | v1 MCP only；companion phase-2 顺序 MCP→skill；one core |
| Target orchestrator(s) | 实现仓自管 MCP；可选 `cn-skillware-design`（包装/投影）；共享本表 Locked |
| Locked — problem (solution-free) | Agent 缺稳定工单工具协议；人类已有网页 |
| Locked — riskiest hypothesis + fail-the-MVP | H1：会二次成功 tool call。「不」：首次成功后 7 日无二次（初值待测）；setup≠激活 |
| Locked — MVP (2–4) | 1 连接+最少工具 2 读路径结构化成功 3 坏输入 tool error 4 写护栏 |
| Locked — named OOS | CLI \| 网页 \| 无 MCP 宿主高 · Companion \| README \| 误选主导 · 四包 day-1 \| 单包 \| 多消费者合同 · 新 Web \| 现网页 \| — · Host 矩阵 \| 一宿主 \| skillware 包装时 |
| Locked — tool metrics | 二次成功 tool call / 首次成功会话 / 7d / 初值待测；leading：选对工具、TTFV；guard：setup≠激活、写无确认 |
| Locked — cross-surface alignment | day-1 N/A；后开 companion/CLI 须同名同默认同错误语义 |
| Open questions | 静态 token？\| API owner \| 否 \| 认证机制句 |
| Non-goals for design | 先不做 CLI；不塞 Host 矩阵；不做业务付费 PRD；密钥不进仓 |
| Preferred hosts / distro (optional) | 任一可连 MCP 宿主即可证伪 |
| Optional stable ids | tickets.list / get / update |
| Altitude | what/why here；Host/overlay → skillware |

**自检：** 摘要 ↔ 表 MVP/OOS/「不」/Target 对齐；冲突以表为准。

---

## Turn 2 · Pivot

**先坏：** day-1 四包齐套；CLI↔MCP 双写；setup=激活；Host 矩阵进 framing。

### Decision delta（只改受影响行）

| 决策 | 现 |
|------|-----|
| 交付面 | **仍 MCP-only v1**；CLI/companion/四包 → 具名 OOS（摘要与表同改） |
| 逻辑布局 | **one core**；拒绝双写 |
| 指标 | **拒绝 setup 完成率**；保持二次 tool call |
| Handoff 内容 | **拒绝** Host 路径矩阵；偏好宿主可一行；双件套保留，不改成业务 PRD |

未改：Primary=MCP、人类网页继续、最少工具集、先摘要后表。
