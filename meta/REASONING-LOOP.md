# Reasoning loop（域无关）

每个 pack 的 orchestrator 必须实现同一六步环（可迭代回跳）：

1. **Clarify** — 功能 / 非功能 / 明确 out-of-scope；挑 2–4 个核心能力。
2. **Quantify** — 用该域的「数字」逼出架构（见下表）。
3. **Compose** — 按路由表 **invoke** 积木 skill；默认最便宜能过约束的方案。
4. **Trade-offs** — 每项重大决策：`solves / worsens / when-to-change`。
5. **Stress** — 失败、降级、恢复；假设每个组件都会坏。
6. **Pivot** — 约束变化时点名失效假设，只重画受影响部分。

## 各域量化什么

| Pack | 量化 |
|------|------|
| frontend | 首屏/TTI 预算、关键路径数、状态面、bundle 体积 |
| mobile | 冷启、包体积、离线、电量、目标平台矩阵 |
| agent | 工具延迟、并发会话、token/成本、成功率、上下文窗 |

## 协作

设计讨论是工作会话：提出 → 邀请批评 → 实时改。不要背成品图。
