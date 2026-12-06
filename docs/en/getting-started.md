# Getting started

[中文](../zh/getting-started.md) · [EN index](./README.md)

## 1. Install one pack

```bash
# From GitHub (recommended)
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-frontend

# Or locally
git clone git@github.com:LeoTrusty/cn-design-skills.git
cd cn-design-skills
npx skills add ./packs/cn-frontend
```

Claude Code:

```bash
claude --plugin-dir ./packs/cn-frontend
```

Swap the path for other packs: `cn-product`, `cn-backend`, `cn-mobile`, `cn-agent`, `cn-delivery`.

## 2. Paste a prompt into your agent

### Product framing

```text
Use cn-product-design for product framing only (no UI/backend/CI architecture):
Consumer grocery web app "XianDaoJia": deals + categories, filtered PLP, PDP, cart/checkout, orders; logged-in recommendations.
Output: one-sentence problem, hypotheses, success metrics, journey priority, MVP (2–4) + named out-of-scope, handoff target pack.
```

### Frontend architecture

```text
Use cn-frontend-design for consumer web design (Next App Router OK):
XianDaoJia: home deals+categories → filtered/sorted list → PDP → cart/checkout → orders.
Constraints: list/PDP SEO-crawlable HTML; logged-in "guess you like"; one FE squad, no microfrontends.
```

### Backend trading path

```text
Use cn-backend-design for XianDaoJia trading path: browse/cart/order/pay webhook/fulfillment;
prevent oversell; cover inventory, idempotency, state machine; every pick needs solves/worsens/change-it-when.
```

## 3. What “good” looks like

Expect: **assumptions + out-of-scope, numbers table, decision table, stress table, pivot list, weakest point**.  
If you only get “use framework X” prose, ask the agent to satisfy the `cn-*-design` answer contract.

Next: [Concepts](./concepts.md) · [XianDaoJia example](./examples/xiandaojia.md)
