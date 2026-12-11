# cn-design-skills 文档（中文）

[English](../en/README.md) · [文档总索引](../../README.md) · [根 README](../../../README.md)

本仓把大量 **系统设计 / 面试题语料蒸馏成可组合积木**，让 Agent（或你）按资深工程师的推理环出定稿——不是背网红架构图。

## 先读哪篇

| 目的 | 文档 |
|------|------|
| 安装 + 复制提示词 | [快速开始](./getting-started.md) |
| 推理环 / 合同 / Settled / **名词扫读** | [核心概念](./concepts.md)（一词一义 → [glossary](../../protocol/glossary.md)） |
| **跨 pack 怎么组合** | [组合用法](./composition.md) |
| **各域专家级理念** | 根 [README §专家级](../../../README.md#专家级怎么写各-pack-理念) · product / frontend / backend / skillware / ai-dev 的 `docs/philosophy.md` |
| 面试 → 资深路径 | [资深工程师路径](./senior-path.md) |
| 各子模块深读 | [modules/](./modules/README.md) |
| **Stewards（治理面）** | [stewards.md](./stewards.md) · modules：[tool-framing](./modules/tool-framing/) · [docs-protocol](./modules/docs-protocol/) · [tech-explore](./modules/tech-explore/) |
| 端到端故事 | [鲜到家旅程](./journeys/xiandaojia.md) · [A 股研究 Skillware](./journeys/ashare-skillware.md) |
| 维护 / 蒸馏 | [维护者](./maintainers.md) |

`cn-ai-dev` 是工程变更工作流 pack，**不设 modules 专页**；见 [packs 一览](./packs.md#cn-ai-dev)、[设计理念](../../../packs/cn-ai-dev/docs/philosophy.md) 与 [pack README](../../../packs/cn-ai-dev/README.md)。

`stewards/` 不是可安装域 pack；给人看的介绍在 [modules/tool-framing](./modules/tool-framing/) · [modules/docs-protocol](./modules/docs-protocol/) · [modules/tech-explore](./modules/tech-explore/)，细则仍在 [`stewards/`](../../../stewards/README.md)。

## 子模块速览

| 模块 | 一句话 | 定稿案例 |
|------|--------|----------|
| [product](./modules/product/) | 问题 / MVP / handoff | [`docs/design/`](../../../packs/cn-product/docs/design/) |
| [frontend](./modules/frontend/) | Web UI → **[GUIDE](../../../packs/cn-frontend/docs/GUIDE.md)** | [鲜到家前端定稿](../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md) |
| [mobile](./modules/mobile/) | App / 离线 → **[GUIDE](../../../packs/cn-mobile/docs/GUIDE.md)** | [feed](../../../packs/cn-mobile/docs/design/smoke-consumer-feed.md) · [离线笔记](../../../packs/cn-mobile/docs/design/smoke-offline-notes.md) |
| [agent](./modules/agent/) | 工具/记忆 → **[GUIDE](../../../packs/cn-agent/docs/GUIDE.md)** | （定稿待补） |
| [backend](./modules/backend/) | 分布式后端 → **[GUIDE](../../../packs/cn-backend/docs/GUIDE.md)** | [交易](../../../packs/cn-backend/docs/design/xiandaojia-trade.md) · [信息流](../../../packs/cn-backend/docs/design/social-news-feed.md) |
| [delivery](./modules/delivery/) | CI/CD / 发布 / 回滚 | [鲜到家交付评测](../../../packs/cn-delivery/docs/design/xian-dao-jia-eval-r1.md) |
| [skillware](./modules/skillware/) | 生产级 skill 产品壳 → **[GUIDE](../../../packs/cn-skillware/docs/GUIDE.md)** | [个股研究](../../../packs/cn-skillware/docs/design/a-share-individual-research.md) · [落地样例](../../../simples/ashare-research/) |
| [tool-framing](./modules/tool-framing/)（steward） | 工具主类 / MVP / handoff | 真源 [`stewards/cn-tool-framing`](../../../stewards/cn-tool-framing/) |
| [docs-protocol](./modules/docs-protocol/)（steward） | 受管 md 分层 / 升格 / 预算 | 真源 [`stewards/cn-docs-protocol`](../../../stewards/cn-docs-protocol/) |
| [tech-explore](./modules/tech-explore/)（steward） | 技术要求发散调研 / landscape | 真源 [`stewards/cn-tech-explore`](../../../stewards/cn-tech-explore/) |
