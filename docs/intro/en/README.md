# cn-design-skills docs (English)

[中文](../zh/README.md) · [Docs hub](../../README.md) · [Root README](../../../README.md) · [README.en.md](../../../README.en.md)

This repo **distills system-design / interview corpora into composable blocks** so agents (or you) ship senior-engineer design docs—not viral diagram memorization.

## Read next

| Goal | Doc |
|------|-----|
| Install + prompts | [Getting started](./getting-started.md) |
| Loop / contract / settled / **vocab skim** | [Concepts](./concepts.md) (one meaning → [glossary](../../protocol/glossary.md)) |
| **Cross-pack composition** | [Composition](./composition.md) |
| **Expert pack philosophies** | Root [README.en §Expert stance](../../../README.en.md#expert-stance-pack-philosophies) · product / frontend / backend / skillware / ai-dev `docs/philosophy.md` |
| Interview → senior path | [Senior path](./senior-path.md) |
| Per-domain deep dive | [modules/](./modules/README.md) |
| **Stewards (governance)** | [stewards.md](./stewards.md) · modules: [tool-framing](./modules/tool-framing/) · [docs-protocol](./modules/docs-protocol/) · [tech-explore](./modules/tech-explore/) |
| End-to-end journeys | [XianDaoJia](./journeys/xiandaojia.md) · [A-share Skillware](./journeys/ashare-skillware.md) |
| Maintainers | [Maintainers](./maintainers.md) |

`cn-ai-dev` has **no modules pages** — see [packs.md](./packs.md#cn-ai-dev), [philosophy](../../../packs/cn-ai-dev/docs/philosophy.md), [landing roadmap](../../../packs/cn-ai-dev/docs/landing-roadmap.en.md), and [pack README](../../../packs/cn-ai-dev/README.md).

`stewards/` are **not** installable domain packs; human intros live under [modules/tool-framing](./modules/tool-framing/) · [modules/docs-protocol](./modules/docs-protocol/) · [modules/tech-explore](./modules/tech-explore/); canonical text stays in [`stewards/`](../../../stewards/README.md).

## Modules at a glance

| Module | One-liner | Design cases |
|--------|-----------|--------------|
| [product](./modules/product/) | Problem / MVP / handoff | [`docs/design/`](../../../packs/cn-product/docs/design/) |
| [frontend](./modules/frontend/) | Web UI → **[GUIDE](../../../packs/cn-frontend/docs/GUIDE.md)** | [XianDaoJia FE](../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md) |
| [mobile](./modules/mobile/) | App / offline → **[GUIDE](../../../packs/cn-mobile/docs/GUIDE.md)** | [feed](../../../packs/cn-mobile/docs/design/smoke-consumer-feed.md) · [offline](../../../packs/cn-mobile/docs/design/smoke-offline-notes.md) |
| [agent](./modules/agent/) | Tools/memory → **[GUIDE](../../../packs/cn-agent/docs/GUIDE.md)** | (no settled sample yet) |
| [backend](./modules/backend/) | Backend → **[GUIDE](../../../packs/cn-backend/docs/GUIDE.md)** | [trade](../../../packs/cn-backend/docs/design/xiandaojia-trade.md) · [feed](../../../packs/cn-backend/docs/design/social-news-feed.md) |
| [delivery](./modules/delivery/) | CI/CD / release / rollback | [delivery eval](../../../packs/cn-delivery/docs/design/xian-dao-jia-eval-r1.md) |
| [skillware](./modules/skillware/) | Production skill shell → **[GUIDE](../../../packs/cn-skillware/docs/GUIDE.md)** | [individual research](../../../packs/cn-skillware/docs/design/a-share-individual-research.md) · [simple](../../../simples/ashare-research/) |
| [tool-framing](./modules/tool-framing/) (steward) | Tool class / MVP / handoff | SoT [`stewards/cn-tool-framing`](../../../stewards/cn-tool-framing/) |
| [docs-protocol](./modules/docs-protocol/) (steward) | Managed md tiers / promote / budgets | SoT [`stewards/cn-docs-protocol`](../../../stewards/cn-docs-protocol/) |
| [tech-explore](./modules/tech-explore/) (steward) | Tech-ask landscape diverge | SoT [`stewards/cn-tech-explore`](../../../stewards/cn-tech-explore/) |
