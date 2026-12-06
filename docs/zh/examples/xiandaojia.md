# 案例：鲜到家（生鲜电商小站）

[English](../../en/examples/xiandaojia.md) · [中文索引](../README.md)

用**同一个产品故事**串起多个 pack，避免「只会装一个前端技能」。

## 故事

面向普通消费者的生鲜电商 Web：**特价 + 分类 → 列表筛选 → PDP → 购物车结算 → 订单**；登录后「猜你喜欢」；列表/PDP 要能 SEO 收录；小团队，先不上微前端。

## 推荐顺序

```text
① cn-product-design     定问题 / MVP / 拒做 / handoff
② cn-frontend-design    Web 架构定稿
③ cn-backend-design     交易 / 库存 / 支付（可并行于②）
④ cn-delivery-design    （可选）流水线与回滚
```

## 仓库里现成的材料

| 步骤 | 提示词 | 定稿 / 产出 |
|------|--------|-------------|
| 产品 | [simple_prompt.md](../../../packs/cn-product/docs/design/simple_prompt.md) | 跑编排器后写入 `packs/cn-product/docs/design/` |
| 前端 | [xian-dao-jia-prompt.md](../../../packs/cn-frontend/docs/design/xian-dao-jia-prompt.md) | 样例定稿 [xiandaojia-consumer-shop.md](../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md) |
| 后端 | [simple_prompt.md](../../../packs/cn-backend/docs/design/simple_prompt.md) | 如 [xiandaojia-trade.md](../../../packs/cn-backend/docs/design/xiandaojia-trade.md) |
| 交付 | [simple_prompt.md](../../../packs/cn-delivery/docs/design/simple_prompt.md) | 跑后落盘 `packs/cn-delivery/docs/design/` |

## 前端定稿里你该扫到的块（验收清单）

- Clarify：具名 out-of-scope、分旅程空/错/拒  
- Quantify：LCP/INP 等带单位  
- Catalog + Interaction map（不能只写「用 Query」）  
- 结算交互 FSM（含超时 → reconciling）  
- Stress 与 Pivot **分节**  
- Weakest：优先钉 SEO 缓存 × 价库新鲜度这类已声明张力  

## 自己跑一遍

1. 安装 `cn-product` → 粘贴产品提示词 → 保存 framing。  
2. 安装 `cn-frontend` → 粘贴前端提示词 → 对照样例定稿结构。  
3. （可选）`cn-design-doc-review` 对照 `git` prior 审有无静默翻盘。
