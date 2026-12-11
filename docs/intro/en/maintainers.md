# Maintainers

[中文](../zh/maintainers.md) · [EN index](./README.md)

| Scenario | Use |
|----------|-----|
| Product design | `cn-*-design` ([modules](./modules/README.md)) |
| Skillware shell | `cn-skillware-design` |
| Design-doc review | `cn-design-doc-review` + overlay |
| Deepen blocks (pack or steward) | `cn-skill-distill` → hand off `cn-skill-evals` |
| Repo publish surface (intro / README / MAP / `.steward`) | `cn-docs-protocol` |
| Find the door / boundaries (not packs) | [stewards.md](./stewards.md) · [modules/tool-framing](./modules/tool-framing/) · [modules/docs-protocol](./modules/docs-protocol/) · [modules/tech-explore](./modules/tech-explore/) · [`stewards/README.md`](../../../stewards/README.md) |

## Bilingual

`docs/intro/zh/*` ↔ `docs/intro/en/*` (including `modules/`, `journeys/`). Root `README.md` ↔ `README.en.md`. `meta/` stays Chinese SoT.

## New pack / modules page

Wire pack + overlays + family meta. Prefer pack-owned public surface (`GUIDE` / `scenarios` / `architecture`); keep `docs/intro/*/modules/<name>/` as **link stubs** only—no duplicated longform. Legacy domains without a pack GUIDE may keep the intro modules triad temporarily.
