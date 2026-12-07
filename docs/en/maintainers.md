# Maintainers

[中文](../zh/maintainers.md) · [EN index](./README.md)

## Day-to-day vs maintenance

| Situation | Use |
|-----------|-----|
| Design a product surface | `cn-*-design` orchestrators |
| Design production skill/agent product shells | `cn-skillware-design` (≠ `skill-creator`, ≠ meta distill) |
| Audit a design doc for flips/gaps | `cn-design-doc-review` + pack overlay |
| Deepen / author building-block text | `cn-skill-distill` (explicit invoke) |

## Bilingual upkeep

See [docs/README.md](../README.md):

- User docs: keep `docs/zh/*` ↔ `docs/en/*` paired  
- Root: `README.md` ↔ `README.en.md`  
- `meta/` contracts: **Chinese single source of truth**; English summaries only in `docs/en/concepts.md` (avoid dual contracts)

## New pack checklist (short)

1. `packs/cn-<domain>/`: plugin, README, orchestrator, commands, agents  
2. `meta/design-doc-review.overlay.md`  
3. Wire: `meta/NAMING.md`, `OWNERSHIP.md`, `REASONING-LOOP.md` quantify row, root READMEs, `docs/zh|en/packs.md`  
4. Sample prompt: `docs/design/simple_prompt.md`  

## GitHub discoverability

Suggested About Description / Topics are at the end of [README.en.md](../../README.en.md); set Topics in the GitHub UI.
