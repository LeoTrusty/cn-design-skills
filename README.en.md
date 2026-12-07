# cn-design-skills

**Composable design skills for AI coding agents** — so [Cursor](https://cursor.com) / [Claude Code](https://claude.ai/code) follow a **reasoning loop** for architecture, instead of memorizing viral diagrams.

Domains: **product framing → frontend / mobile / agent / backend → delivery (CI/CD) → AI-dev engineering workflow → Skillware (production skill products)**.

> [中文 README](./README.md) · **[Full docs](./docs/README.md)** ([English](./docs/en/README.md) · [中文](./docs/zh/README.md))

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Docs](https://img.shields.io/badge/docs-zh%20%7C%20en-informational)](./docs/README.md)
[![Packs](https://img.shields.io/badge/packs-8-informational)](./docs/en/packs.md)

---

## 30 seconds

| You are… | You get… |
|----------|----------|
| Building with AI agents | One prompt → **persistable design doc** (budgets, API catalogs, failure tables) |
| Tired of template answers | **Clarify → quantify → compose blocks → trade-offs → stress → when to change** |
| Maintaining a skill library | Family contracts + distill + design-doc review (catch silent flips) |

**Not** a system-design answer key. **Is** method + building-block routing for agents.

---

## Install (copy-paste)

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-frontend
# Other packs: change path to packs/cn-product | cn-backend | cn-mobile | cn-agent | cn-delivery | cn-ai-dev | cn-skillware
```

```bash
git clone git@github.com:LeoTrusty/cn-design-skills.git
claude --plugin-dir ./packs/cn-frontend
```

Prompts & steps → **[Getting started](./docs/en/getting-started.md)**  
End-to-end story → **[XianDaoJia example](./docs/en/examples/xiandaojia.md)**

---

## Packs

| Pack | Entry skill | Docs |
|------|-------------|------|
| product | `cn-product-design` | [overview](./docs/en/packs.md) · [pack README](./packs/cn-product/README.md) |
| frontend | `cn-frontend-design` | same · [pack README](./packs/cn-frontend/README.md) |
| mobile | `cn-mobile-design` | [pack README](./packs/cn-mobile/README.md) |
| agent | `cn-agent-design` | [pack README](./packs/cn-agent/README.md) |
| backend | `cn-backend-design` | [pack README](./packs/cn-backend/README.md) |
| delivery | `cn-delivery-design` | [pack README](./packs/cn-delivery/README.md) |
| ai-dev | `cn-ai-dev-design` | [pack README](./packs/cn-ai-dev/README.md) |
| skillware | `cn-skillware-design` | [pack README](./packs/cn-skillware/README.md) |

Concepts (loop / settled rules) → [docs/en/concepts.md](./docs/en/concepts.md)

---

## Layout

```text
meta/           family contracts (Chinese SoT): loop, design contract, distill, review
docs/zh|en/     user docs (paired bilingual)
packs/cn-*      installable domain packs
hosts/          thin Cursor (etc.) adapters
```

---

## GitHub Topics / About

Configured on the repository About (maintainer reference):

`agent-skills` · `cursor` · `claude-code` · `system-design` · `software-architecture` · `frontend` · `backend` · `devops` · `ai-agents` · `react` · `nextjs`

Description:  
`Composable system design skills for AI coding agents (Cursor / Claude) — frontend, backend, agent, delivery, product framing`

---

## License

[MIT](./LICENSE) · Maturity notes in [docs/en/packs.md](./docs/en/packs.md)
