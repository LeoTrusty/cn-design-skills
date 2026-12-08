# 资深工程师路径（面试语料 → 可组合定稿）

[English](../en/senior-path.md) · [中文索引](./README.md)

本仓的积木正文大量来自 **系统设计面试题、失败模式、行业实践** 的蒸馏——目标不是「背答案」，而是练出资深工程师在白板上（或 Agent 会话里）会用的 **方法 + 积木路由**。

## 你要练的肌肉

1. **Clarify** — 具名假设、拒做、MVP，而不是上来画框  
2. **Quantify** — 用该域数字逼架构（QPS / LCP / 冷启 / token 成本…）  
3. **Compose** — 按名加载积木，禁止凭记忆整本百科  
4. **Trade-offs** — Decision | Solves | Worsens | Change it when…  
5. **Stress + Pivot** — 故障表与「信号 X → 只重画 Y」分节  

权威：`meta/REASONING-LOOP.md` · `meta/DESIGN-CONTRACT.md` · 摘要 [concepts.md](./concepts.md)

## 按域练

| 域 | 怎么当「资深」 | 入口 |
|----|----------------|------|
| Backend | 面试题分治 + 背信封数字 + 自测 | [backend 模块](./modules/backend/) · [study-path](../../../packs/cn-backend/docs/study-path.md) · [GUIDE](../../../packs/cn-backend/docs/GUIDE.md) |
| Frontend | 预算驱动 + Catalog/Interaction，拒模板栈 | [frontend](./modules/frontend/) · [鲜到家定稿](../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md) |
| Mobile | 冷启/离线/进程死亡，不把 Web 答案贴过来 | [mobile](./modules/mobile/) |
| Agent | 工具协议/权限/成本，不当「多调几个 LLM」 | [agent](./modules/agent/) |
| Delivery | DORA / 晋升 / 回滚，不写应用领域逻辑 | [delivery](./modules/delivery/) |
| Product | 切刀与 handoff，不写 QPS/路由 | [product](./modules/product/) |
| Skillware | 脚本门禁 + 产物真相源，不做玩具 SKILL.md | [skillware](./modules/skillware/) |

## 建议节奏

```text
① 读推理环 + 一个域 GUIDE / study-path（半天）
② 打开该 pack meta/evals/evals.json，按题自测（勿先看 with_skill）
③ 对照仓库 docs/design/* 定稿结构自评分
④ 换一题 / 换一域；再练跨 pack 组合（鲜到家）
```

Backend 练习银行与评分条：`packs/cn-backend/meta/evals/`（见 study-path §6）。  
其他 pack 的 `meta/evals/` 同样可用于 with-skill vs baseline 自测。

## 定稿案例地图（优先打开）

| 案例 | Pack | 链接 |
|------|------|------|
| 鲜到家 C 端店 | frontend | [xiandaojia-consumer-shop.md](../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md) |
| 鲜到家交易 | backend | [xiandaojia-trade.md](../../../packs/cn-backend/docs/design/xiandaojia-trade.md) · [HTML 图](../../../packs/cn-backend/docs/design/xiandaojia-trade-architecture.html) |
| 社交信息流 | backend | [social-news-feed.md](../../../packs/cn-backend/docs/design/social-news-feed.md) · [HTML 图](../../../packs/cn-backend/docs/design/social-news-feed-architecture.html) |
| 消费者 Feed / 离线笔记 | mobile | [smoke-consumer-feed](../../../packs/cn-mobile/docs/design/smoke-consumer-feed.md) · [smoke-offline-notes](../../../packs/cn-mobile/docs/design/smoke-offline-notes.md) |
| A 股个股研究 Skillware | skillware | [a-share-individual-research.md](../../../packs/cn-skillware/docs/design/a-share-individual-research.md) |
| 落地可跑样例 | skillware → simples | [ashare-research](../../../simples/ashare-research/) |

跨域故事：[鲜到家旅程](./journeys/xiandaojia.md) · [组合用法](./composition.md)
