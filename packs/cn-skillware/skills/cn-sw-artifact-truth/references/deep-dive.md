# Artifact truth — deep dive

## Why separate `_runtime/` and `_output/`

| | Install-state / overlay | Artifacts |
|--|-------------------------|-----------|
| Writer | setup / customize tools | pipeline stages |
| On skill update | may rebuild / must migrate overlay | **keep** |
| Example | `_bmad/`, `_bmad/custom/` | `_bmad-output/`, `.boss/<feature>/` |

Mixing them teaches agents to “clean config” and delete user work.

## Template priority

1. Project: `<artifact-root-parent>/templates/<name>.template` or `.pipe/templates/`  
2. Shipped skill `templates/`  
3. Fill with real content via Write  

Project templates exist so teams customize **document shape** without forking skills (related to overlay, but files often live near artifact UX — still label `kind: overlay` if under a shared parent).

## Minimal DAG sketch

```text
brief → prd ─┬→ architecture → review → tasks → verify
             └→ ui-spec (opt)
```

Each arrow is a `requires` edge the orchestrator and checker both honor.

## Checkpoint

Store resume cursor under `<feature>/.meta/` (or initiative `.meta/`). Resume must not duplicate side effects: writers are idempotent or staged.
