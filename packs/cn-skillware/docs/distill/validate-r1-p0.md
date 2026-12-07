# Validate R1-P0 — cn-skillware

Corpus: boss-skill `check-artifacts.mjs` + artifact-guide；BMAD customize/`_bmad`/`_bmad-output`；rstack evidence pattern；ECC hooks/gates（精神拷贝，非依赖）。

## Claims → landing

| Claim | Verdict | Landing |
|-------|---------|---------|
| Checker owns only what a script can decide; judgment → verifier | ACCEPT | `cn-sw-determinism-boundary` |
| Exit non-zero on fail; usage error ≠ check fail (codes 0/1/2) | ACCEPT | `cn-sw-determinism-boundary` |
| Structure ladder: exists → placeholders → section shape → typed patterns (GWT, verdict uniqueness) | ACCEPT | `cn-sw-determinism-boundary` + deep-dive |
| Prompt/chat 「done」 never certifies completion | ACCEPT | `cn-sw-determinism-boundary` Stress |
| Overlay keys = compatibility promise; expose only what varies | ACCEPT | `cn-sw-config-overlay` |
| Defaults must run with zero overrides; no dead keys (declare≠hardcode) | ACCEPT | `cn-sw-config-overlay` |
| Resolve via script; skill never hand-merges TOML / writes own overlays | ACCEPT | `cn-sw-config-overlay` (+ provider) |
| Team/user overlay under install-state custom/; survives update | ACCEPT | `cn-sw-config-overlay` 三分 |
| `_runtime/` ≠ `_output/`；artifacts never wiped by skill update | ACCEPT | `cn-sw-artifact-truth` + config When NOT |
| Feature-scoped root + DAG edges; summary-first for MD artifacts | ACCEPT | `cn-sw-artifact-truth` |
| Same tree may hold overlay/checkpoint — label `kind` | ACCEPT | `cn-sw-artifact-truth` |
| Project templates override shipped templates | ACCEPT | `cn-sw-artifact-truth` |
| Default surfaces: skills+scripts; hooks when ignore-exit-code risk; agents/ not default | ACCEPT | `cn-sw-runtime-surface` |
| Host without hooks → degrade to script+verifier, document gap | ACCEPT | `cn-sw-runtime-surface` Stress + providers |
| Nine-persona / ECC full module matrix as required day-1 | REJECT | — |
| skill-creator as architecture SoT | REJECT | — |
| Full Tier3 live scoring | EVAL-ONLY / defer evals session | `meta/evals` |

## Fork test

Strip Boss/BMAD/Claude/Cursor names → checker/verifier split, 三分, surface ladder still hold → **generic**. Host hook capability → **providers**.

## Negatives checked

- Does not steal `cn-agent` tool/memory  
- Does not steal `cn-ai-dev` impl loop  
- Does not invent skill-creator handoff  
- Does not make host `agents/` default  
