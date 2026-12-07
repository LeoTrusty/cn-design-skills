# Getting started

[中文](../zh/getting-started.md) · [EN index](./README.md)

## 1. Install a pack

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-frontend
claude --plugin-dir ./packs/cn-frontend
```

Swap path for: `cn-product` · `cn-backend` · `cn-mobile` · `cn-agent` · `cn-delivery` · `cn-skillware` · `cn-ai-dev`.

Compose installs: usually product + frontend + backend; skill products → skillware. See [composition](./composition.md).

## 2. Copy prompts (XianDaoJia)

Same Chinese prompts work as design inputs (domain language in settled docs is mostly Chinese today). Full prompts + artifacts → [XianDaoJia journey](./journeys/xiandaojia.md).

**Product** — run `cn-product-design` for problem / MVP / refusals / handoff (no FE/BE/CI prose).

**Frontend** — run `cn-frontend-design` for SEO list/PDP shop with checkout; one FE team, no microfrontends.

**Backend** — run `cn-backend-design` for browse/cart/order/pay/fulfill; anti-oversell; inventory, idempotency, state machines with solves/worsens/change-it-when.

## 3. What good looks like

Assumptions & refusals · numeric budgets · decision table · failure table · Pivot · Weakest · Skills composed. Framework-name essays fail the contract.

Next: [concepts](./concepts.md) · [modules](./modules/README.md) · [senior path](./senior-path.md)
