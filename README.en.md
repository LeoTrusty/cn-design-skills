# cn-design-skills

**Composable design skills for AI coding agents** — distilled from system-design / interview corpora so [Cursor](https://cursor.com) / [Claude Code](https://claude.ai/code) follow a **senior-engineer reasoning loop**, not viral diagrams.

Domains: **product → frontend / mobile / agent / backend → delivery → Skillware**; plus **ai-dev** (coding workflow; no dedicated modules pages).

> [中文 README](./README.md) · **[Full docs](./docs/README.md)** ([English](./docs/intro/en/README.md) · [中文](./docs/intro/zh/README.md))

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Docs](https://img.shields.io/badge/docs-zh%20%7C%20en-informational)](./docs/README.md)
[![Packs](https://img.shields.io/badge/packs-8-informational)](./docs/intro/en/packs.md)

---

## 30 seconds

| You are… | You get… |
|----------|----------|
| Building with AI agents | One prompt → **persistable design doc** |
| Interview prep / senior craft | **[Senior path](./docs/intro/en/senior-path.md)** + pack `docs/design/` cases |
| Crossing domains | **[Composition](./docs/intro/en/composition.md)** (product handoff → FE/BE/…) |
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

Cross-pack chains → [composition](./docs/intro/en/composition.md). mobile / agent / delivery philosophy notes TBD — see [packs](./docs/intro/en/packs.md).

---

## Install

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-frontend
# Also: cn-product | cn-backend | cn-mobile | cn-agent | cn-delivery | cn-skillware | cn-ai-dev
```

- Prompts → **[Getting started](./docs/intro/en/getting-started.md)**  
- Journeys → **[XianDaoJia](./docs/intro/en/journeys/xiandaojia.md)** · **[A-share Skillware](./docs/intro/en/journeys/ashare-skillware.md)**  
- Modules → **[docs/intro/en/modules/](./docs/intro/en/modules/README.md)**

---

## Packs → module docs

**Background:** Each pack is an installable **domain plugin**: turn a fuzzy ask into a persistable design for that domain (budgets, decision tables, failure tables)—not viral-diagram memorization. Typical story: product handoff → FE/BE/… → delivery; shipable skill products → skillware; sparse-human coding → ai-dev. Cross-cutting tool shape / docs governance → **Stewards** below—do not stuff those into a business pack.

| Pack | Entry | Background / philosophy | Docs |
|------|-------|-------------------------|------|
| product | `cn-product-design` | Routes/QPS before scope → thin PRD + MVP/refusals + handoff first · [philosophy](./packs/cn-product/docs/philosophy.md) | [modules/product](./docs/intro/en/modules/product/) |
| frontend | `cn-frontend-design` | Web/SEO/BFF talks that name frameworks → budgets force architecture (CWV/state/fetch) · [philosophy](./packs/cn-frontend/docs/philosophy.md) | **[GUIDE](./packs/cn-frontend/docs/GUIDE.md)** ([stub](./docs/intro/en/modules/frontend/)) |
| mobile | `cn-mobile-design` | App/offline/cross-platform detail piles → cold start, size, offline, platform matrix first | **[GUIDE](./packs/cn-mobile/docs/GUIDE.md)** ([stub](./docs/intro/en/modules/mobile/)) |
| agent | `cn-agent-design` | Tool agents that only discuss models → tools/memory/permissions/cost + failure modes | **[GUIDE](./packs/cn-agent/docs/GUIDE.md)** ([stub](./docs/intro/en/modules/agent/)) |
| backend | `cn-backend-design` | Vague “high traffic” → QPS/consistency/failure modes · [philosophy](./packs/cn-backend/docs/philosophy.md) | **[GUIDE](./packs/cn-backend/docs/GUIDE.md)** ([stub](./docs/intro/en/modules/backend/)) |
| delivery | `cn-delivery-design` | “Just add CI” → pipeline, release, rollback, testable delivery | [modules/delivery](./docs/intro/en/modules/delivery/) |
| skillware | `cn-skillware-design` | Toy single-file SKILL → production shell (script gates/config layers/host matrix) · [philosophy](./packs/cn-skillware/docs/philosophy.md) | **[GUIDE](./packs/cn-skillware/docs/GUIDE.md)** (repo [stub](./docs/intro/en/modules/skillware/) only) |
| ai-dev | `cn-ai-dev-design` | Agents editing code with no gates → reversible autonomy / irreversible human gates / stop at ready-for-PR · [philosophy](./packs/cn-ai-dev/docs/philosophy.md) | [pack README](./packs/cn-ai-dev/README.md) (no modules page) |

Index: [packs.md](./docs/intro/en/packs.md) · [concepts](./docs/intro/en/concepts.md) · [composition](./docs/intro/en/composition.md)

---

## Stewards → module docs

**Background:** The Packs table above covers **domain settled design** (product / FE-BE / skill shell / coding loop). Two cross-cutting jobs do not belong in a business pack—tool shape still unclear (CLI vs MCP vs skill), and how managed docs get tiered, promoted, and budgeted. Those live under `stewards/`: **beside** packs, distillable, but **not** installable as domain plugins; not business JTBD, not skill-shell architecture.

Overview → [docs/intro/en/stewards.md](./docs/intro/en/stewards.md) · [`stewards/README.md`](./stewards/README.md)

| Steward | Entry | Background / owns | Docs |
|---------|-------|-------------------|------|
| tool-framing | `cn-tool-framing` | Jumping into skillware (or misusing product) before the tool class is set → primary class + MVP/OOS + handoff first | [modules/tool-framing](./docs/intro/en/modules/tool-framing/) · [`SKILL`](./stewards/cn-tool-framing/SKILL.md) |
| docs-protocol | `cn-docs-protocol` | Docs grow forever, drafts treated as protocol, agents preload the tree → tiers / promote / budgets / path gate | [modules/docs-protocol](./docs/intro/en/modules/docs-protocol/) · [`SKILL`](./stewards/cn-docs-protocol/SKILL.md) |

---

## Layout

Agents editing this repo: start with **[AGENTS.md](./AGENTS.md)** (boundaries + hard rules). The layout table there is the SoT for folder roles.

| Path | Role |
|------|------|
| `packs/cn-*` | Installable domain plugins (Packs table) |
| `stewards/cn-*` | Family governance (Stewards table; **not** packs) |
| `docs/intro/{zh,en}/` | Human-facing repo intro (bilingual) |
| `.steward/` | Docs path gate (`docs.toml`) |

---

## License

[MIT](./LICENSE) · Maturity: [docs/intro/en/packs.md](./docs/intro/en/packs.md)
