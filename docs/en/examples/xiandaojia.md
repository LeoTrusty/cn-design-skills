# Example: XianDaoJia (grocery web shop)

[中文](../../zh/examples/xiandaojia.md) · [EN index](../README.md)

One **product story** across packs — so you do not stop after installing frontend alone.

## Story

Consumer grocery **web** app: **deals + categories → filtered PLP → PDP → cart/checkout → orders**; logged-in recommendations; list/PDP must be SEO-crawlable; small team, no microfrontends yet.

## Suggested order

```text
① cn-product-design      frame problem / MVP / refusals / handoff
② cn-frontend-design     web architecture doc
③ cn-backend-design      trading / inventory / payments (can parallel ②)
④ cn-delivery-design     (optional) pipeline & rollback
```

## Materials in this repo

| Step | Prompt | Artifact |
|------|--------|----------|
| Product | [simple_prompt.md](../../../packs/cn-product/docs/design/simple_prompt.md) | Write under `packs/cn-product/docs/design/` after the run |
| Frontend | [xian-dao-jia-prompt.md](../../../packs/cn-frontend/docs/design/xian-dao-jia-prompt.md) | Sample settled doc [xiandaojia-consumer-shop.md](../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md) |
| Backend | [simple_prompt.md](../../../packs/cn-backend/docs/design/simple_prompt.md) | e.g. [xiandaojia-trade.md](../../../packs/cn-backend/docs/design/xiandaojia-trade.md) |
| Delivery | [simple_prompt.md](../../../packs/cn-delivery/docs/design/simple_prompt.md) | Persist under `packs/cn-delivery/docs/design/` |

## Frontend doc checklist (what “good” contains)

- Clarify: named out-of-scope, per-journey empty/error/deny  
- Quantify: LCP/INP with units  
- Catalog + Interaction map (not “we use Query” prose)  
- Checkout interaction FSM (incl. timeout → reconciling)  
- Stress and Pivot as **separate** sections  
- Weakest: prefer tensions already stated (e.g. SEO cache × price freshness)  

## Run it yourself

1. Install `cn-product` → paste product prompt → save framing.  
2. Install `cn-frontend` → paste frontend prompt → compare structure to the sample doc.  
3. (Optional) `cn-design-doc-review` vs git prior for silent decision flips.
