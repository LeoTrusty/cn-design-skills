# OWNERSHIP — lx 面归属（二次开发）

> **tier:** unmanaged · 本目录附属  
> **上游真源:** [`meta/OWNERSHIP.md`](../../../meta/OWNERSHIP.md) · [`packs/cn-ai-dev/meta/OWNERSHIP.pack.md`](../../../packs/cn-ai-dev/meta/OWNERSHIP.pack.md)  
> **规则:** 一事实一归属；跨面 **链接**，不复制长文。本文件只切 **lx 外围产品** vs 内核 vs 兄弟 pack。

## lx 拥有（可深写 / 可落盘）

| Concern | lx 落点（建议） |
|---------|-----------------|
| 变更轮次 artifact 根与文件名 | `.lx/<change-id>/` + [ARTIFACT-CONTRACT.md](./ARTIFACT-CONTRACT.md) |
| 阶段机检脚本 | `scripts/check-run-artifacts.*` 等 |
| 宿主薄入口 / 阶段命令 | `commands/` 或 Cursor/Claude 薄入口（禁默认 ship） |
| 试点仓瘦壳模板 | AGENTS / CONSTRAINTS / Map / Status **种子** |
| 开场提示词模板 | 意图 + 自治档位 + 禁止 auto-ship |
| 链出插座字段 | 何时停、链谁、handoff 薄字段进 Map/规格 |
| （P2）可安装壳 / 配置三分 | 对齐 skillware；不替代内核合同 |
| （P3）simples / 人闸·返工度量 | 试点故事与计数，非百科 |

## 必须消费（invoke，不拥有正文）

| Concern | Owner skill（裸名） |
|---------|---------------------|
| 编排 | `cn-ai-dev-design` |
| 变更类型 / 配方 | `cn-ai-dev-change-router` |
| 瘦上下文 R0 | `cn-ai-dev-project-context` |
| 自治 / 读写点 | `cn-ai-dev-autonomy-contract` |
| 规格 / 切片 / 实现环 | `cn-ai-dev-impl-spec` · `task-slice` · `impl-loop` |
| 验证 / 审阅 | `cn-ai-dev-verification` · `code-review` |
| 调研 / 对齐 / 重构 / bootstrap | 对应 `cn-ai-dev-*` |
| 决策 / ADR | `cn-ai-dev-decision-docs` |

完整表 → pack [`OWNERSHIP.pack.md`](../../../packs/cn-ai-dev/meta/OWNERSHIP.pack.md)。

## 必须链出（糊了就停，不在 lx 深写）

| Need | Link |
|------|------|
| 做不做 / MVP / Gherkin handoff | `cn-product-*` |
| Web / mobile / backend / agent 架构 | 对应 `cn-*-design` |
| CI / 金丝雀 / 发版 / 回滚 | `cn-delivery-*` |
| 受管 md 分层 / 升格 / 预算 | `cn-docs-protocol` |
| 可安装 skill 产品壳细部 | `cn-skillware` / `cn-sw-*` |
| 设计定稿合同审阅 | `cn-design-doc-review` + 本目录 overlay / pack overlay |
| 工具主类（CLI/MCP/…） | `cn-tool-framing`（禁止蒸进 product 或 lx 业务正文） |

## 明确不拥有

- `cn-ai-dev/skills` 下任何新百科积木（product / FE / BE / delivery）  
- 蒸馏过程稿当日常纪律（`docs/distill/sources-*`）  
- 打回上游节点 / LOOP 引擎语义（agent-loop 产品，非本面）  
- 九人格全栈默认管道  

## 冲突仲裁

1. 理念 / 执行环合同 → **pack `cn-ai-dev`**  
2. 路径闸 / docs tier → **cn-docs-protocol** + `.steward/docs.toml`  
3. lx 仅在「插座形状、产物路径、机检、宿主入口」上扩展；扩展不得削弱 [DESIGN-INVARIANTS.md](./DESIGN-INVARIANTS.md) / [FORBIDDEN.md](./FORBIDDEN.md)
