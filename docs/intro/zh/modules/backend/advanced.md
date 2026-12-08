# cn-backend — 高级用法

[English](../../../en/modules/backend/advanced.md) · [介绍](./README.md) · [架构](./architecture.md)

## 面试 / 自测节奏

按 [study-path.md](../../../../../packs/cn-backend/docs/study-path.md)：

1. 推理环 + failure-modes（含 0–5 质量条）  
2. 背信封数字 + `botec.py`  
3. L0→L7 积木 syllabus（**service-decomposition 非默认早步**）  
4. `meta/evals/evals.json` 多轮题自测，再对照 `iteration-N/`

## 与其他 pack

| 对方 | 边界 |
|------|------|
| frontend / mobile | 客户端接口交互 / BFF 塑形归 FE/Mobile；服务端契约链本包 `api-design` |
| delivery | 容量与数据面韧性归本包；如何安全推环境归 delivery |
| product | 先 handoff，再估 QPS |

## 定稿对照

- 交易链路防超卖 / 幂等 / 状态机 → [xiandaojia-trade.md](../../../../../packs/cn-backend/docs/design/xiandaojia-trade.md)  
- Feed 推拉 / 扇出 → [social-news-feed.md](../../../../../packs/cn-backend/docs/design/social-news-feed.md)  

每个选型含 **solves / worsens / change-it-when**；Stress ≥5 或关键依赖全覆盖。
