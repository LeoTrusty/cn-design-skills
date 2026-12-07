# Packs

[中文](../zh/packs.md) · [EN index](./README.md)

Each pack is **installable on its own**. Entry skill = `cn-<domain>-design`.

| Pack | What it solves | Entry | Status | Dig deeper |
|------|----------------|-------|--------|------------|
| [cn-product](../../packs/cn-product) | Problem, hypotheses, metrics, MVP, handoff | `cn-product-design` | thin scaffold | [README](../../packs/cn-product/README.md) |
| [cn-frontend](../../packs/cn-frontend) | Web UI architecture | `cn-frontend-design` | more mature | [README](../../packs/cn-frontend/README.md) · [GUIDE](../../packs/cn-frontend/docs/GUIDE.md) |
| [cn-mobile](../../packs/cn-mobile) | Apps (RN/Flutter/KMP…) | `cn-mobile-design` | deepening | [README](../../packs/cn-mobile/README.md) |
| [cn-agent](../../packs/cn-agent) | Agent tools/memory/permissions/cost | `cn-agent-design` | more mature | [README](../../packs/cn-agent/README.md) |
| [cn-backend](../../packs/cn-backend) | Backend & distributed systems | `cn-backend-design` | migrated in | [README](../../packs/cn-backend/README.md) |
| [cn-delivery](../../packs/cn-delivery) | CI/CD, promotion, release, rollback | `cn-delivery-design` | scaffold | [README](../../packs/cn-delivery/README.md) |
| [cn-ai-dev](../../packs/cn-ai-dev) | AI eng change: route/context/autonomy/impl loop | `cn-ai-dev-design` | R1 distill | [README](../../packs/cn-ai-dev/README.md) |
| [cn-skillware](../../packs/cn-skillware) | Production skill products: surface/gates/artifacts/config/packaging | `cn-skillware-design` | scaffold | [README](../../packs/cn-skillware/README.md) · [GUIDE](../../packs/cn-skillware/docs/GUIDE.md) |

## Which pack?

```text
Don't know MVP / what to refuse yet?     → cn-product
Web UI, SEO, state, BFF shaping?       → cn-frontend
Native / cross-platform app?           → cn-mobile
Tool-using agent / MCP / sandbox?      → cn-agent
Inventory, queues, shards, consistency? → cn-backend
Pipelines, envs, canary, IaC?          → cn-delivery
Iterate / refactor / research / autonomy coding? → cn-ai-dev
Installable configurable skill/agent product? → cn-skillware
```

## Commands

Under each pack `commands/`: `/design-product` · `/design-frontend` · `/design-mobile` · `/design-backend` · `/design-delivery` · `/design-ai-dev` · `/design-skillware`.

## Install example

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-backend
```
