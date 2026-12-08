# cn-agent — 介绍

[English](../../../en/modules/agent/README.md) · [模块索引](../README.md) · [高级](./advanced.md) · [架构](./architecture.md)

Agent 系统设计 pack（**server + local 共包**）。积木写协议 / 记忆 / 权限 / 检索 / 通道 / 运行时；`providers/server.md` 与 `local.md` 映射托管多租户 vs 单机 CLI/IDE agent。

## 何时用

- 工具型 Agent、MCP、权限沙箱、记忆与检索、编排与成本  
- **不是**「多调几个 LLM」散文；**不是** Skillware 产品壳（那是 `cn-skillware`）  

## 入口

| 类型 | 名 |
|------|----|
| Skill | `cn-agent-design` |
| Command | `/design-agent`（见 pack `commands/`） |

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-agent
```

[pack README](../../../../../packs/cn-agent/README.md) · [GUIDE](../../../../../packs/cn-agent/docs/GUIDE.md)

## 积木（摘要）

`requirements-scoping` · `tool-protocol` · `prompt-channels` · `memory-context` · `retrieval` · `orchestration` · `run-lifecycle` · `typed-judgment` · `permissions-sandbox` · `observability-evals` · `runtime-cost` · `scaling-evolution` · `architecture-diagram`

## 定稿案例

当前 `packs/cn-agent/docs/design/` **尚无 settled 样例定稿**。练习请：

1. 读 [GUIDE](../../../../../packs/cn-agent/docs/GUIDE.md)  
2. 用 `meta/evals/evals.json` 自测  
3. 需要「可安装 skill 产品」时改走 [skillware](../skillware/)（如 [A 股研究定稿](../../../../../packs/cn-skillware/docs/design/a-share-individual-research.md)）
