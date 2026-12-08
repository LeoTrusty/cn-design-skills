# 旅程：鲜到家（跨 Pack 组合）

[English](../../en/journeys/xiandaojia.md) · [中文索引](../README.md) · [组合用法](../composition.md)

用**同一个产品故事**串多个 pack——这是本仓「可组合」的主示范。

## 故事

面向普通消费者的生鲜电商 Web：**特价 + 分类 → 列表筛选 → PDP → 购物车结算 → 订单**；登录后「猜你喜欢」；列表/PDP 要能 SEO 收录；小团队，先不上微前端。

## 推荐顺序

```text
① cn-product-design     定问题 / MVP / 拒做 / handoff
② cn-frontend-design    Web 架构定稿
③ cn-backend-design     交易 / 库存 / 支付（可并行于②）
④ cn-delivery-design    （可选）流水线与回滚
⑤ cn-mobile-design      （可选）若要 App / 离线
```

模块深读：[product](../modules/product/) · [frontend](../modules/frontend/) · [backend](../modules/backend/) · [delivery](../modules/delivery/) · [mobile](../modules/mobile/)

## 仓库材料（直接打开）

| 步骤 | 提示词 | 定稿 / 图 |
|------|--------|-----------|
| 产品 | [simple_prompt.md](../../../../packs/cn-product/docs/design/simple_prompt.md) | 跑编排器后写入 `packs/cn-product/docs/design/` |
| 前端 | [xian-dao-jia-prompt.md](../../../../packs/cn-frontend/docs/design/xian-dao-jia-prompt.md) | **[xiandaojia-consumer-shop.md](../../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md)** |
| 后端 | [simple_prompt.md](../../../../packs/cn-backend/docs/design/simple_prompt.md) | **[xiandaojia-trade.md](../../../../packs/cn-backend/docs/design/xiandaojia-trade.md)** · [HTML](../../../../packs/cn-backend/docs/design/xiandaojia-trade-architecture.html) |
| 交付 | [simple_prompt.md](../../../../packs/cn-delivery/docs/design/simple_prompt.md) | [xian-dao-jia-eval-r1.md](../../../../packs/cn-delivery/docs/design/xian-dao-jia-eval-r1.md) |
| 移动（可选） | — | [smoke-consumer-feed](../../../../packs/cn-mobile/docs/design/smoke-consumer-feed.md) 作形态参考 |

## 前端定稿验收清单

- Clarify：具名 out-of-scope、分旅程空/错/拒  
- Quantify：LCP/INP 等带单位  
- Catalog + Interaction map  
- 结算交互 FSM（含超时 → reconciling）  
- Stress 与 Pivot **分节**；Weakest 钉 SEO 缓存 × 价库新鲜度等张力  

## 自己跑一遍

1. 安装 `cn-product` → 粘贴产品提示词 → 保存 framing / handoff。  
2. 安装 `cn-frontend` → 粘贴前端提示词 → 对照样例定稿结构。  
3. 安装 `cn-backend` → 交易链路；对照 `xiandaojia-trade`。  
4. （可选）`cn-design-doc-review` 对照 git prior 审静默翻盘。
