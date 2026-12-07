# Packs

[中文](../zh/packs.md) · [EN index](./README.md)

Installable alone; prefer story composition ([composition.md](./composition.md)). Deep dives → **[modules/](./modules/README.md)** (except cn-ai-dev).

| Pack | Solves | Entry | Docs |
|------|--------|-------|------|
| [cn-product](../../packs/cn-product) | Problem, MVP, handoff | `cn-product-design` | [modules/product](./modules/product/) |
| [cn-frontend](../../packs/cn-frontend) | Web UI | `cn-frontend-design` | [modules/frontend](./modules/frontend/) |
| [cn-mobile](../../packs/cn-mobile) | App / offline / Hybrid | `cn-mobile-design` | [modules/mobile](./modules/mobile/) |
| [cn-agent](../../packs/cn-agent) | Tools/memory/permissions/cost | `cn-agent-design` | [modules/agent](./modules/agent/) |
| [cn-backend](../../packs/cn-backend) | Backend & distributed | `cn-backend-design` | [modules/backend](./modules/backend/) |
| [cn-delivery](../../packs/cn-delivery) | CI/CD, release, rollback | `cn-delivery-design` | [modules/delivery](./modules/delivery/) |
| [cn-skillware](../../packs/cn-skillware) | Production skill shell | `cn-skillware-design` | [modules/skillware](./modules/skillware/) |
| [cn-ai-dev](../../packs/cn-ai-dev) | AI eng change workflow | `cn-ai-dev-design` | **No modules page** · [pack README](../../packs/cn-ai-dev/README.md) |

<a id="cn-ai-dev"></a>

## cn-ai-dev (no module pages)

Change routing / thin context / autonomy / impl loop — coding workflow, not domain encyclopedias. Chain `cn-*-design` for architecture; chain `cn-skillware` for skill products.

## Which pack?

```text
Unknown MVP / refusals?     → cn-product
Web / SEO / BFF shaping?    → cn-frontend
Native / offline app?       → cn-mobile
Tool agent / MCP / sandbox? → cn-agent
Shards / queues / consistency? → cn-backend
Canary / IaC / rollback?    → cn-delivery
Installable skill product?  → cn-skillware
Autonomous coding loop?     → cn-ai-dev
```
