# Stewards (family governance)

[中文](../zh/stewards.md) · [EN index](./README.md)

When the tool shape is still unclear, managed docs keep growing into noise, or a tech ask needs a multi-source landscape first—those are **not** jobs for a domain pack.  
`stewards/` sits **beside** `packs/`: distillable, **not** installable domain plugins. They cover tool-shape framing, managed-docs policy, and tech landscape diverge — **not** business JTBD, and **not** skill-shell architecture.

> **Source of truth lives under `stewards/`.** Repo intro keeps background and boundaries; it does not restate `SKILL.md` / `references/`. Human deep-dives → [modules/tool-framing](./modules/tool-framing/) · [modules/docs-protocol](./modules/docs-protocol/) · [modules/tech-explore](./modules/tech-explore/).

## Current surfaces

| Steward | Owns | Human intro | Entry | Light prompts |
|---------|------|-------------|-------|---------------|
| [cn-tool-framing](../../../stewards/cn-tool-framing/) | Tool primary class (CLI / MCP / skill / companion…) → MVP/OOS → handoff | [modules/tool-framing](./modules/tool-framing/) | [`SKILL.md`](../../../stewards/cn-tool-framing/SKILL.md) | [scenarios](../../../stewards/cn-tool-framing/docs/scenarios.md) |
| [cn-docs-protocol](../../../stewards/cn-docs-protocol/) | Managed md tiers / promote / budgets; `.steward` path gate | [modules/docs-protocol](./modules/docs-protocol/) | [`SKILL.md`](../../../stewards/cn-docs-protocol/SKILL.md) | [scenarios](../../../stewards/cn-docs-protocol/docs/scenarios.md) |
| [cn-tech-explore](../../../stewards/cn-tech-explore/) | Tech-ask multi-source diverge → LandscapeBrief under `.steward/explore/out` then stop | [modules/tech-explore](./modules/tech-explore/) | [`SKILL.md`](../../../stewards/cn-tech-explore/SKILL.md) | [scenarios](../../../stewards/cn-tech-explore/docs/scenarios.md) |

Directory index → [`stewards/README.md`](../../../stewards/README.md). This repo’s path gates → [`.steward/docs.toml`](../../../.steward/docs.toml) · [`.steward/explore.toml`](../../../.steward/explore.toml). Beachheads → [`docs/MAP.md`](../../MAP.md).

## vs packs

```text
Business app / market / JTBD?        → cn-product (pack), not a steward
Tool class still unclear?            → cn-tool-framing
Already “build a skill shell”?       → cn-skillware (pack); optional tool-framing first
Coding loop / autonomous edits?      → cn-ai-dev (pack); do not steam docs policy into it
Managed md / promote / budgets?      → cn-docs-protocol
Tech ask needs option landscape first? → cn-tech-explore (stop at Brief; no code)
```

## Boundaries

| Is | Is not |
|----|--------|
| Family governance / framing skills | Installable domain packs |
| `stewards/cn-<purpose>/` naming | Hijacking `cn-*-design` for domain settled docs |
| Distill into `references/` | Turning the whole-repo README into an encyclopedia |
| Product steward | **Not built** — do not invent a parallel surface |

Maintainers: [maintainers](./maintainers.md). Deepen text via `cn-skill-distill`.
