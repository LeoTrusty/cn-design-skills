# Pack 一览

[English](../en/packs.md) · [中文索引](./README.md)

每个 pack **可单独安装**；推荐按故事 **组合**（[composition.md](./composition.md) — 含**总串图**、八个 `cn-*-design`、以及 `cn-ai-dev` 全技能链）。深读请进 **[modules/](./modules/README.md)**（除 cn-ai-dev）。

| Pack | 解决什么 | 入口 | 文档 |
|------|----------|------|------|
| [cn-product](../../../packs/cn-product) | 问题、MVP、handoff | `cn-product-design` | [philosophy](../../../packs/cn-product/docs/philosophy.md) · [modules/product](./modules/product/) |
| [cn-frontend](../../../packs/cn-frontend) | Web UI 架构 | `cn-frontend-design` | **[GUIDE](../../../packs/cn-frontend/docs/GUIDE.md)** · [仓级桩](./modules/frontend/) |
| [cn-mobile](../../../packs/cn-mobile) | App / 离线 / Hybrid | `cn-mobile-design` | **[GUIDE](../../../packs/cn-mobile/docs/GUIDE.md)** · [仓级桩](./modules/mobile/) |
| [cn-agent](../../../packs/cn-agent) | 工具/记忆/权限/成本 | `cn-agent-design` | **[GUIDE](../../../packs/cn-agent/docs/GUIDE.md)** · [仓级桩](./modules/agent/) |
| [cn-backend](../../../packs/cn-backend) | 后端与分布式 | `cn-backend-design` | **[GUIDE](../../../packs/cn-backend/docs/GUIDE.md)** · [仓级桩](./modules/backend/) |
| [cn-delivery](../../../packs/cn-delivery) | CI/CD、发布、回滚 | `cn-delivery-design` | [modules/delivery](./modules/delivery/) |
| [cn-skillware](../../../packs/cn-skillware) | 生产级 skill 产品壳（**对外模块**） | `cn-skillware-design` | **[GUIDE](../../../packs/cn-skillware/docs/GUIDE.md)** · [scenarios](../../../packs/cn-skillware/docs/scenarios.md) · [仓级桩](./modules/skillware/) |
| [cn-ai-dev](../../../packs/cn-ai-dev) | AI 工程变更工作流 | `cn-ai-dev-design` | [philosophy](../../../packs/cn-ai-dev/docs/philosophy.md) · [scenarios](../../../packs/cn-ai-dev/docs/scenarios.md) · [pack README](../../../packs/cn-ai-dev/README.md) |

<a id="cn-ai-dev"></a>

## cn-ai-dev（无子模块专页）

路由 / 瘦上下文 / 自治续跑 / 实现环 / 验证证据——**改代码工作流**，不抢各域架构百科。理念见 [philosophy.md](../../../packs/cn-ai-dev/docs/philosophy.md)；场景×配方见 [scenarios.md](../../../packs/cn-ai-dev/docs/scenarios.md)；**落地路线**见 [landing-roadmap.md](../../../packs/cn-ai-dev/docs/landing-roadmap.md)。需要系统定稿时链对应 `cn-*-design`；需要 skill 产品壳时链 `cn-skillware`。

## 怎么选

```text
还不知道 MVP / 拒做？              → cn-product
Web / SEO / BFF 塑形？            → cn-frontend
原生/跨端 / 离线？                 → cn-mobile
工具 Agent / MCP / 沙箱？         → cn-agent
库存、队列、分片、一致性？         → cn-backend
流水线、金丝雀、IaC？             → cn-delivery
可安装可配置的 skill 产品？       → cn-skillware
迭代/重构/高自治改代码？           → cn-ai-dev
工具主类未定 / 受管 docs 政策 / landscape 调研？ → stewards（非 pack）→ [stewards.md](./stewards.md)
```

命令：`/design-product` · `/design-frontend` · `/design-mobile` · `/design-backend` · `/design-delivery` · `/design-skillware` · `/design-ai-dev` · `/design-agent`
