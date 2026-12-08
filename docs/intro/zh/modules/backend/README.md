# cn-backend — 介绍

[English](../../../en/modules/backend/README.md) · [模块索引](../README.md) · [高级](./advanced.md) · [架构](./architecture.md)

后端 / 分布式系统设计 pack。公共力在积木正文；云映射在 `references/providers/`（generic + aws/azure/gcp 等）。理念：[philosophy](../../../../../packs/cn-backend/docs/philosophy.md)。

**强相关：** 面试题分治与失败模式蒸馏最深的一域——见 [study-path](../../../../../packs/cn-backend/docs/study-path.md) 与 [GUIDE](../../../../../packs/cn-backend/docs/GUIDE.md)。

## 何时用

- 容量、存储、缓存、消息、一致性、韧性、服务分解  
- 系统面试 / 资深后端白板设计  

## 入口

| 类型 | 名 |
|------|----|
| Skill | `cn-backend-design` |
| Command | `/design-backend` |
| Agent | `cn-backend-orchestrator` |

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-backend
```

积木分层 L0–L7：[pack README](../../../../../packs/cn-backend/README.md)

## 定稿案例（必看）

| 材料 | 路径 |
|------|------|
| 鲜到家交易 | [xiandaojia-trade.md](../../../../../packs/cn-backend/docs/design/xiandaojia-trade.md) |
| 交易架构 HTML | [xiandaojia-trade-architecture.html](../../../../../packs/cn-backend/docs/design/xiandaojia-trade-architecture.html) |
| 社交信息流 | [social-news-feed.md](../../../../../packs/cn-backend/docs/design/social-news-feed.md) |
| 信息流 HTML | [social-news-feed-architecture.html](../../../../../packs/cn-backend/docs/design/social-news-feed-architecture.html) |
| 提示词 | [simple_prompt.md](../../../../../packs/cn-backend/docs/design/simple_prompt.md) |

资深路径：[senior-path.md](../../senior-path.md) · 旅程：[鲜到家](../../journeys/xiandaojia.md)
