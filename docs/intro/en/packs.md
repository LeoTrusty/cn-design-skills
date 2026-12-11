# Packs

[中文](../zh/packs.md) · [EN index](./README.md)

Installable alone; prefer story composition ([composition.md](./composition.md) — big picture, eight `cn-*-design` entries, full `cn-ai-dev` skill chain). Deep dives → **[modules/](./modules/README.md)** (except cn-ai-dev).

| Pack | Solves | Entry | Docs |
|------|--------|-------|------|
| [cn-product](../../../packs/cn-product) | Problem, MVP, handoff | `cn-product-design` | [philosophy](../../../packs/cn-product/docs/philosophy.md) · [modules/product](./modules/product/) |
| [cn-frontend](../../../packs/cn-frontend) | Web UI | `cn-frontend-design` | **[GUIDE](../../../packs/cn-frontend/docs/GUIDE.md)** · [repo stub](./modules/frontend/) |
| [cn-mobile](../../../packs/cn-mobile) | App / offline / Hybrid | `cn-mobile-design` | **[GUIDE](../../../packs/cn-mobile/docs/GUIDE.md)** · [repo stub](./modules/mobile/) |
| [cn-agent](../../../packs/cn-agent) | Tools/memory/permissions/cost | `cn-agent-design` | **[GUIDE](../../../packs/cn-agent/docs/GUIDE.md)** · [repo stub](./modules/agent/) |
| [cn-backend](../../../packs/cn-backend) | Backend & distributed | `cn-backend-design` | **[GUIDE](../../../packs/cn-backend/docs/GUIDE.md)** · [repo stub](./modules/backend/) |
| [cn-delivery](../../../packs/cn-delivery) | CI/CD, release, rollback | `cn-delivery-design` | [modules/delivery](./modules/delivery/) |
| [cn-skillware](../../../packs/cn-skillware) | Production skill shell (**external module**) | `cn-skillware-design` | **[GUIDE](../../../packs/cn-skillware/docs/GUIDE.md)** · [scenarios](../../../packs/cn-skillware/docs/scenarios.md) · [repo stub](./modules/skillware/) |
| [cn-ai-dev](../../../packs/cn-ai-dev) | AI eng change workflow | `cn-ai-dev-design` | [philosophy](../../../packs/cn-ai-dev/docs/philosophy.md) · [scenarios](../../../packs/cn-ai-dev/docs/scenarios.md) · [pack README](../../../packs/cn-ai-dev/README.md) |

<a id="cn-ai-dev"></a>

## cn-ai-dev (no module pages)

Change routing / thin context / autonomy / impl loop — coding workflow, not domain encyclopedias. Philosophy: [philosophy.md](../../../packs/cn-ai-dev/docs/philosophy.md); recipes: [scenarios.md](../../../packs/cn-ai-dev/docs/scenarios.md); **landing roadmap:** [landing-roadmap.en.md](../../../packs/cn-ai-dev/docs/landing-roadmap.en.md) ([中文](../../../packs/cn-ai-dev/docs/landing-roadmap.md)). Chain `cn-*-design` for architecture; chain `cn-skillware` for skill products.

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
Tool class unclear / docs policy / landscape explore? → stewards (not packs) → [stewards.md](./stewards.md)
```
