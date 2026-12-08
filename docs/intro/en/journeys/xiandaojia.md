# Journey: XianDaoJia (cross-pack)

[中文](../../zh/journeys/xiandaojia.md) · [EN index](../README.md) · [composition](../composition.md)

One product story across packs — the main composition demo.

## Story

Consumer grocery Web: deals + categories → filter list → PDP → cart checkout → orders; personalized recs after login; SEO for list/PDP; small team, no microfrontends yet.

## Order

```text
① cn-product-design
② cn-frontend-design
③ cn-backend-design   (parallel OK with ②)
④ cn-delivery-design  (optional)
⑤ cn-mobile-design    (optional)
```

Modules: [product](../modules/product/) · [frontend](../modules/frontend/) · [backend](../modules/backend/) · [delivery](../modules/delivery/) · [mobile](../modules/mobile/)

## Artifacts in repo

| Step | Prompt | Settled / diagram |
|------|--------|-------------------|
| Product | [simple_prompt.md](../../../../packs/cn-product/docs/design/simple_prompt.md) | write under product `docs/design/` |
| Frontend | [xian-dao-jia-prompt.md](../../../../packs/cn-frontend/docs/design/xian-dao-jia-prompt.md) | **[xiandaojia-consumer-shop.md](../../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md)** |
| Backend | [simple_prompt.md](../../../../packs/cn-backend/docs/design/simple_prompt.md) | **[xiandaojia-trade.md](../../../../packs/cn-backend/docs/design/xiandaojia-trade.md)** · [HTML](../../../../packs/cn-backend/docs/design/xiandaojia-trade-architecture.html) |
| Delivery | [simple_prompt.md](../../../../packs/cn-delivery/docs/design/simple_prompt.md) | [xian-dao-jia-eval-r1.md](../../../../packs/cn-delivery/docs/design/xian-dao-jia-eval-r1.md) |
| Mobile | — | [smoke-consumer-feed](../../../../packs/cn-mobile/docs/design/smoke-consumer-feed.md) |

FE checklist: named out-of-scope · numeric budgets · Catalog + Interaction · checkout FSM · Stress ≠ Pivot. Optional: `cn-design-doc-review` vs git prior.
