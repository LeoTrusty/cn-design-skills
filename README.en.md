# cn-design-skills

**Composable design skills for AI coding agents** — distilled from system-design / interview corpora so [Cursor](https://cursor.com) / [Claude Code](https://claude.ai/code) follow a **senior-engineer reasoning loop**, not viral diagrams.

Domains: **product → frontend / mobile / agent / backend → delivery → Skillware**; plus **ai-dev** (coding workflow; no dedicated modules pages).

> [中文 README](./README.md) · **[Full docs](./docs/README.md)** ([English](./docs/en/README.md) · [中文](./docs/zh/README.md))

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Docs](https://img.shields.io/badge/docs-zh%20%7C%20en-informational)](./docs/README.md)
[![Packs](https://img.shields.io/badge/packs-8-informational)](./docs/en/packs.md)

---

## 30 seconds

| You are… | You get… |
|----------|----------|
| Building with AI agents | One prompt → **persistable design doc** |
| Interview prep / senior craft | **[Senior path](./docs/en/senior-path.md)** + pack `docs/design/` cases |
| Crossing domains | **[Composition](./docs/en/composition.md)** (product handoff → FE/BE/…) |
| Maintaining the library | Family contracts + distill + design-doc review |

**Not** an answer key. **Is** method + block routing + composable packs.

---

## Expert stance (pack philosophies)

Senior craft is testable force, not name-dropping. Packs with a philosophy note:

| Pack | One-liner | Full note |
|------|-----------|-----------|
| **product** | Thin PRD: solution-free problem + MVP 2–4 + named refusals + empty/error/deny; handoff only — no routes/QPS | [philosophy](./packs/cn-product/docs/philosophy.md) |
| **frontend** | Budgets force architecture: CWV numbers; state triad; fetch catalog + interaction map; measure before memo wallpaper | [philosophy](./packs/cn-frontend/docs/philosophy.md) |
| **backend** | Numbers + failure modes: turn “high traffic” into QPS/R:W; trade-off columns; assume breakage; redraw only the hit piece | [philosophy](./packs/cn-backend/docs/philosophy.md) |
| **skillware** | Not toy SKILL.md: script veto for fake-complete; config layers survive upgrade; artifacts ≠ config; honest host matrix | [philosophy](./packs/cn-skillware/docs/philosophy.md) |
| **ai-dev** | Sparse humans, long AI runs: reversible autonomy / irreversible gates; lean context; command evidence; stop at ready-for-PR. Next: [expand periphery & land](./packs/cn-ai-dev/docs/landing-roadmap.en.md) | [philosophy](./packs/cn-ai-dev/docs/philosophy.md) |

Cross-pack chains → [composition](./docs/en/composition.md). mobile / agent / delivery philosophy notes TBD — see [packs](./docs/en/packs.md).

---

## Install

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-frontend
# Also: cn-product | cn-backend | cn-mobile | cn-agent | cn-delivery | cn-skillware | cn-ai-dev
```

- Prompts → **[Getting started](./docs/en/getting-started.md)**  
- Journeys → **[XianDaoJia](./docs/en/journeys/xiandaojia.md)** · **[A-share Skillware](./docs/en/journeys/ashare-skillware.md)**  
- Modules → **[docs/en/modules/](./docs/en/modules/README.md)**

---

## Packs → module docs

| Pack | Entry | Philosophy | Docs |
|------|-------|------------|------|
| product | `cn-product-design` | [philosophy](./packs/cn-product/docs/philosophy.md) | [modules/product](./docs/en/modules/product/) |
| frontend | `cn-frontend-design` | [philosophy](./packs/cn-frontend/docs/philosophy.md) | [modules/frontend](./docs/en/modules/frontend/) |
| mobile | `cn-mobile-design` | — | [modules/mobile](./docs/en/modules/mobile/) |
| agent | `cn-agent-design` | — | [modules/agent](./docs/en/modules/agent/) |
| backend | `cn-backend-design` | [philosophy](./packs/cn-backend/docs/philosophy.md) | [modules/backend](./docs/en/modules/backend/) |
| delivery | `cn-delivery-design` | — | [modules/delivery](./docs/en/modules/delivery/) |
| skillware | `cn-skillware-design` | [philosophy](./packs/cn-skillware/docs/philosophy.md) | [modules/skillware](./docs/en/modules/skillware/) |
| ai-dev | `cn-ai-dev-design` | [philosophy](./packs/cn-ai-dev/docs/philosophy.md) | [pack README](./packs/cn-ai-dev/README.md) (no modules page) |

---

## Layout

```text
meta/                 family contracts (Chinese SoT)
docs/zh|en/           user docs
  modules/<pack>/     intro · advanced · architecture (except ai-dev)
  journeys/           cross-pack stories
packs/cn-*            installable packs (+ docs/design cases)
simples/              runnable landings
hosts/                thin host adapters
```

---

## License

[MIT](./LICENSE) · Maturity: [docs/en/packs.md](./docs/en/packs.md)
