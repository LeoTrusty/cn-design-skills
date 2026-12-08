# cn-frontend — 介绍

[English](../../../en/modules/frontend/README.md) · [模块索引](../README.md) · [高级](./advanced.md) · [架构](./architecture.md)

Web 前端设计 pack。正文写**公共力**；平台映射现阶段以 **React** 为主（`providers/react.md`）。理念：[philosophy](../../../../../packs/cn-frontend/docs/philosophy.md)。

## 何时用

- 路由 / SSR·CSR / 客户端 vs server state / 数据获取与 BFF 塑形  
- 需要 Catalog + Interaction map、结算类交互 FSM、性能预算（LCP/INP/CLS）  

## 入口

| 类型 | 名 |
|------|----|
| Skill | `cn-frontend-design` |
| Command | `/design-frontend` |
| Agent | `cn-frontend-orchestrator` |

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-frontend
```

## 积木（摘要）

编排器 + `cn-fe-requirements-scoping` · `ux-budget` · `routing` · `view-composition` · `client-state` · `server-state` · `data-fetching` · `rendering-perf` · `error-ux` · `scaling-evolution` · `architecture-diagram` 等。

完整表：[pack README](../../../../../packs/cn-frontend/README.md) · 失败信号：[GUIDE](../../../../../packs/cn-frontend/docs/GUIDE.md)

## 定稿案例（必看）

| 材料 | 路径 |
|------|------|
| **鲜到家 C 端定稿** | [xiandaojia-consumer-shop.md](../../../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md) |
| 提示词 | [xian-dao-jia-prompt.md](../../../../../packs/cn-frontend/docs/design/xian-dao-jia-prompt.md) |
| 设计目录 | [docs/design/](../../../../../packs/cn-frontend/docs/design/) |

旅程：[鲜到家](../../journeys/xiandaojia.md)
