# cn-backend — 架构图

[English](../../../en/modules/backend/architecture.md) · [介绍](./README.md) · [高级](./advanced.md)

## 积木分层（L0–L7）

```mermaid
flowchart TB
  O[cn-backend-design]
  O --> L0[L0 Frame: scoping / back-of-envelope]
  O --> L1[L1 Edge: DNS / LB / CDN]
  O --> L2[L2 Services: API / decomposition]
  O --> L3[L3 State: storage / cache / blob / search…]
  O --> L4[L4 Async: messaging / scheduling]
  O --> L5[L5 Correctness: consistency]
  O --> L6[L6 Ops: resilience / observability / logging]
  O --> L7[L7 Growth: scaling-evolution]
  O --> R[architecture-diagram]
```

## 案例图（仓库内 HTML）

| 案例 | 打开 |
|------|------|
| 鲜到家交易 | [xiandaojia-trade-architecture.html](../../../../../packs/cn-backend/docs/design/xiandaojia-trade-architecture.html) |
| 社交信息流 | [social-news-feed-architecture.html](../../../../../packs/cn-backend/docs/design/social-news-feed-architecture.html) |

会话内也可 invoke `cn-backend-architecture-diagram` 按定稿生成图。
